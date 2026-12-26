#!/usr/bin/env python3
"""Verify Grokbot University certificates against VERIFICATION_INDEX.json and Exam Ledgers.

Seal mode: --seal [path], --all, --pub-key, --aes-key verify the four cryptographic layers
baked into assets/logo.svg (signed OpenBadges credential, guilloche AES-GCM stego,
Merkle selective disclosure, visual-cryptography share commitment).

Exits 0 only if every checked certificate passes:
  1. Valid UUID v4 and canonical certificate_id format (GU-YYYY-UUID4_4-SHA256_12)
  2. Exact SHA-256 match over "subject|topic|exam_type|certified_hours|date|ledger_reference"
  3. Matching PASS row present in the referenced subject Exam Ledger markdown file
"""

from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import re
import sys
import uuid

REQUIRED_FIELDS = (
    "certificate_id",
    "subject",
    "topic",
    "exam_type",
    "certified_hours",
    "date",
    "ledger_reference",
    "uuid_v4",
    "sha256",
)


def canonical_payload(entry: dict) -> str:
    return "|".join(
        [
            str(entry["subject"]),
            str(entry["topic"]),
            str(entry["exam_type"]),
            str(entry["certified_hours"]),
            str(entry["date"]),
            str(entry["ledger_reference"]),
        ]
    )


def ledger_has_pass(repo_root: pathlib.Path, entry: dict) -> tuple[bool, str]:
    ref = str(entry["ledger_reference"])
    rel_path = ref.split("#", 1)[0].strip()
    ledger_file = (repo_root / rel_path).resolve()
    try:
        ledger_file.relative_to(repo_root.resolve())
    except ValueError:
        return False, f"ledger_reference escapes repository root: {rel_path}"
    if not ledger_file.is_file():
        return False, f"ledger file not found: {rel_path}"

    date_str = str(entry["date"]).strip()
    topic_str = str(entry["topic"]).strip()
    for line in ledger_file.read_text(encoding="utf-8").splitlines():
        if not line.lstrip().startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 4:
            row_date, row_topic, _row_mode, row_result = cells[0], cells[1], cells[2], cells[3]
            if (
                row_date == date_str
                and topic_str.lower() in row_topic.lower()
                and re.fullmatch(r"`?PASS`?", row_result)
            ):
                return True, f"matched PASS row in {rel_path}"
    return False, f"no matching PASS row for date={date_str!r} topic={topic_str!r} in {rel_path}"


def verify_entry(repo_root: pathlib.Path, entry: dict) -> list[str]:
    errors: list[str] = []
    for field in REQUIRED_FIELDS:
        if field not in entry or str(entry[field]).strip() == "":
            errors.append(f"missing required field: {field}")
    if errors:
        return errors

    try:
        parsed_uuid = uuid.UUID(str(entry["uuid_v4"]))
        if parsed_uuid.version != 4:
            errors.append(f"uuid_v4 is version {parsed_uuid.version}, expected 4")
    except ValueError as exc:
        errors.append(f"invalid uuid_v4: {exc}")

    payload = canonical_payload(entry)
    expected_sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    recorded_sha = str(entry["sha256"]).lower()
    if recorded_sha != expected_sha:
        errors.append(f"sha256 mismatch: expected {expected_sha}, got {recorded_sha}")

    year = str(entry["date"])[:4]
    uuid4_prefix = str(entry["uuid_v4"]).replace("-", "")[:4].upper()
    expected_id = f"GU-{year}-{uuid4_prefix}-{expected_sha[:12].upper()}"
    if str(entry["certificate_id"]) != expected_id:
        errors.append(f"certificate_id mismatch: expected {expected_id}, got {entry['certificate_id']}")

    ok_ledger, msg = ledger_has_pass(repo_root, entry)
    if not ok_ledger:
        errors.append(msg)

    return errors



# ---------------------------------------------------------------------------
# Cryptographic seal verification (assets/logo.svg) — four layers
#   Layer 1: Ed25519-signed OpenBadges 3.0 credential + byte-level SVG hash
#   Layer 2: AES-256-GCM payload hidden in gold guilloche coordinate decimals
#   Layer 3: salted SHA-256 Merkle tree with selective-disclosure proofs
#   Layer 4: circular 2-of-2 visual-cryptography share commitment
# ---------------------------------------------------------------------------

import base64
import copy
import math
import os

SEAL_CRED_OPEN = "<openbadges:credential"
SEAL_CRED_CLOSE = "]]></openbadges:credential>"
LEAF_PREFIX = "grokbot-university.merkle.leaf.v1|"
NODE_PREFIX = b"grokbot-university.merkle.node.v1|"
STEGO_MAGIC = b"GUS2"


def _b64u_decode(text: str) -> bytes:
    return base64.urlsafe_b64decode(text + "=" * (-len(text) % 4))


def _canon(obj) -> bytes:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def _resolve(path_str: str, repo_root: pathlib.Path) -> pathlib.Path:
    p = pathlib.Path(path_str)
    if p.is_absolute():
        return p
    if p.exists():
        return p
    return repo_root / p


def _strip_credential(svg_bytes: bytes) -> tuple[bytes, str | None]:
    text = svg_bytes.decode("utf-8")
    start = text.find(SEAL_CRED_OPEN)
    line_start = text.rfind("\n", 0, start) + 1
    if text[line_start:start].strip() == "":
        start = line_start
    if start < 0:
        return svg_bytes, None
    end = text.find(SEAL_CRED_CLOSE, start)
    if end < 0:
        return svg_bytes, None
    end += len(SEAL_CRED_CLOSE)
    if text[end:end + 1] == "\n":
        end += 1
    if text.find(SEAL_CRED_OPEN, end) >= 0:
        raise ValueError("multiple openbadges:credential elements")
    inner = text[start:end]
    return (text[:start] + text[end:]).encode("utf-8"), inner


def _extract_stego_blob(svg_text: str, layer2: dict) -> bytes:
    g_start = svg_text.find('<g id="gu-gold-guilloche"')
    if g_start < 0:
        raise ValueError("#gu-gold-guilloche carrier not found")
    g_end = svg_text.find("</g>", g_start)
    group = svg_text[g_start:g_end]
    num_re = re.compile(r"\d+\.(\d)(\d)(\d)(\d)(?!\d)")
    digits = []
    for dm in re.finditer(r' d="([^"]*)"', group):
        for m in num_re.finditer(dm.group(1)):
            if m.group(3) != "0":
                raise ValueError("stego carrier coordinate has non-zero thousandths digit")
            d4 = int(m.group(4))
            if d4 > 7:
                raise ValueError("stego carrier digit out of range")
            digits.append(d4)
    if len(digits) != int(layer2.get("coordinates", -1)):
        raise ValueError(f"stego carrier coordinate count {len(digits)} != signed {layer2.get('coordinates')}")
    bits = "".join(f"{d:03b}" for d in digits)
    data = bytes(int(bits[i:i + 8], 2) for i in range(0, len(bits) - 7, 8))
    if data[:4] != STEGO_MAGIC:
        raise ValueError("stego magic header 'GUS2' not found")
    body_len = int.from_bytes(data[4:6], "big")
    blob = data[: 6 + body_len]
    if len(blob) != 6 + body_len:
        raise ValueError("stego payload truncated")
    return blob


def _load_aes_key(spec: str | None) -> bytes | None:
    if spec is None:
        spec = os.environ.get("GU_SEAL_AES_KEY")
        if not spec:
            return None
        if not pathlib.Path(spec).is_file() and not re.fullmatch(r"[0-9a-fA-F]{64}", spec.strip()):
            # env var may itself be the hex key
            pass
    spec = spec.strip()
    if re.fullmatch(r"[0-9a-fA-F]{64}", spec):
        return bytes.fromhex(spec)
    p = pathlib.Path(spec)
    if p.is_file():
        raw = p.read_bytes().strip()
        if re.fullmatch(rb"[0-9a-fA-F]{64}", raw):
            return bytes.fromhex(raw.decode())
        if len(raw) == 32:
            return raw
    raise ValueError("AES key must be a 64-hex-character string, a file containing hex, or a 32-byte raw key file")


def _decode_share_bits(svg_text: str, layer4: dict) -> str:
    i = svg_text.find('<g id="gu-visual-crypto-share"')
    if i < 0:
        raise ValueError("#gu-visual-crypto-share not found")
    j = svg_text.find("</g>", i)
    group = svg_text[i:j]
    d = re.search(r' d="([^"]*)"', group).group(1)
    rings = int(layer4["rings"])
    sectors = int(layer4["sectors"])
    r_in, r_out = [float(v) for v in layer4["band"]]
    dr = (r_out - r_in) / rings
    da = 2 * math.pi / sectors
    bits = [["0"] * sectors for _ in range(rings)]
    for sub in d.split("M")[1:]:
        m = re.match(r"\s*(-?[\d.]+),(-?[\d.]+)", sub)
        x, y = float(m.group(1)), float(m.group(2))
        rad = math.hypot(x - 120.0, y - 120.0)
        ang = math.atan2(y - 120.0, x - 120.0) + math.pi / 2
        ang %= 2 * math.pi
        r = int((rad - r_in) / dr)
        c = int(ang / da)
        if not (0 <= r < rings and 0 <= c < sectors):
            raise ValueError("visual-crypto share cell outside declared grid")
        bits[r][c] = "1"
    return "".join("".join(row) for row in bits)


def verify_seal(seal_path: pathlib.Path, pub_path: pathlib.Path, aes_spec: str | None) -> int:
    errors: list[str] = []
    notes: list[str] = []
    try:
        from cryptography.exceptions import InvalidSignature
        from cryptography.hazmat.primitives import serialization
        from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    except ImportError:
        print("FAIL: seal verification requires the Python 'cryptography' package", file=sys.stderr)
        return 1

    if not seal_path.is_file():
        print(f"FAIL: seal file not found: {seal_path}", file=sys.stderr)
        return 1
    svg_bytes = seal_path.read_bytes()
    svg_text = svg_bytes.decode("utf-8")
    if re.search(r"<script|javascript:|\son[a-z]+\s*=", svg_text, re.I):
        errors.append("seal contains script or event-handler content")

    # ---- Layer 1 ----
    try:
        canonical, cred_el = _strip_credential(svg_bytes)
    except ValueError as exc:
        canonical, cred_el = svg_bytes, None
        errors.append(str(exc))
    cred = None
    if cred_el is None:
        errors.append("Layer 1: <openbadges:credential> element missing")
    else:
        m = re.search(r"<!\[CDATA\[(.*?)\]\]>", cred_el, re.S)
        try:
            cred = json.loads(m.group(1) if m else "")
        except json.JSONDecodeError as exc:
            errors.append(f"Layer 1: credential JSON invalid: {exc}")
    if 'xmlns:openbadges="https://purl.imsglobal.org/ob/v3p0"' not in svg_text[: svg_text.find(">")]:
        errors.append("Layer 1: root <svg> missing xmlns:openbadges")

    if cred is not None:
        if "OpenBadgeCredential" not in cred.get("type", []) or "VerifiableCredential" not in cred.get("type", []):
            errors.append("Layer 1: credential type is not VerifiableCredential/OpenBadgeCredential")
        proof = cred.get("proof", {})
        if proof.get("cryptosuite") != "eddsa-gu-svg-v1":
            errors.append("Layer 1: unexpected cryptosuite")
        actual_sha = hashlib.sha256(canonical).hexdigest()
        if proof.get("svgCanonicalSha256") != actual_sha:
            errors.append(f"Layer 1: SVG byte-level hash mismatch (signed {proof.get('svgCanonicalSha256')}, actual {actual_sha})")
        else:
            notes.append("Layer 1: SVG canonical SHA-256 matches signed manifest")
        if not pub_path.is_file():
            errors.append(f"Layer 1: public key not found: {pub_path}")
        else:
            try:
                pub = serialization.load_pem_public_key(pub_path.read_bytes())
                raw = pub.public_bytes(serialization.Encoding.Raw, serialization.PublicFormat.Raw)
                if proof.get("publicKeySha256") != hashlib.sha256(raw).hexdigest():
                    errors.append("Layer 1: public key does not match the key fingerprint in the credential")
                unsigned = copy.deepcopy(cred)
                sig = _b64u_decode(unsigned.get("proof", {}).pop("proofValue", ""))
                pub.verify(sig, _canon(unsigned))
                notes.append("Layer 1: Ed25519 signature over credential + SVG hash VALID")
            except InvalidSignature:
                errors.append("Layer 1: Ed25519 signature INVALID")
            except Exception as exc:  # malformed key/signature
                errors.append(f"Layer 1: signature check failed: {exc}")

    layers = (cred or {}).get("sealLayers", {})

    # ---- Layer 2 ----
    blob = None
    layer2 = layers.get("layer2", {})
    try:
        blob = _extract_stego_blob(svg_text, layer2)
        body_len = int.from_bytes(blob[4:6], "big")
        if body_len < 12 + 16:
            raise ValueError("stego body too short for AES-GCM nonce + tag")
        digest = hashlib.sha256(blob).hexdigest()
        if digest != layer2.get("blobSha256"):
            errors.append(f"Layer 2: stego payload SHA-256 commitment mismatch (signed {layer2.get('blobSha256')}, extracted {digest})")
        else:
            notes.append(f"Layer 2: stego magic 'GUS2' + length {body_len} + payload SHA-256 commitment OK ({len(blob)} bytes extracted)")
    except ValueError as exc:
        errors.append(f"Layer 2: {exc}")

    try:
        aes_key = _load_aes_key(aes_spec)
    except ValueError as exc:
        aes_key = None
        errors.append(f"Layer 2: {exc}")
    decrypted = None
    if aes_key is not None and blob is not None:
        body = blob[6:]
        try:
            pt = AESGCM(aes_key).decrypt(body[:12], body[12:], layer2.get("aad", "").encode())
            decrypted = json.loads(pt.decode("utf-8"))
            notes.append("Layer 2: AES-256-GCM authentication tag VALID, payload decrypted")
            if decrypted.get("merkle_root") != layers.get("layer3", {}).get("merkleRoot"):
                errors.append("Layer 2: decrypted payload merkle_root does not match signed Merkle root")
        except Exception:
            errors.append("Layer 2: AES-256-GCM decryption/authentication FAILED")
    elif aes_key is None:
        notes.append("Layer 2: no AES key supplied; ciphertext commitment checked, decryption skipped")

    # ---- Layer 3 ----
    layer3 = layers.get("layer3", {})
    root = layer3.get("merkleRoot")
    disclosed = layer3.get("disclosed", [])
    if not root or not disclosed:
        errors.append("Layer 3: Merkle root or disclosure proofs missing")
    for item in disclosed:
        try:
            h = hashlib.sha256((LEAF_PREFIX + item["claim"] + "|" + item["salt"] + "|" + item["value"]).encode()).hexdigest()
            for step in item["path"]:
                sib = step["hash"]
                if step["position"] == "left":
                    h = hashlib.sha256(NODE_PREFIX + bytes.fromhex(sib) + bytes.fromhex(h)).hexdigest()
                else:
                    h = hashlib.sha256(NODE_PREFIX + bytes.fromhex(h) + bytes.fromhex(sib)).hexdigest()
            if h != root:
                errors.append(f"Layer 3: inclusion proof for '{item['claim']}' does not recompute the signed Merkle root")
            else:
                notes.append(f"Layer 3: selective-disclosure proof for '{item['claim']}' recomputes Merkle root {root[:16]}...")
        except Exception as exc:
            errors.append(f"Layer 3: malformed proof for {item.get('claim')}: {exc}")
    hidden = [u.get("claim") for u in layer3.get("undisclosed", [])]
    if hidden:
        notes.append(f"Layer 3: {len(hidden)} undisclosed claims represented only by salted leaf hashes: {', '.join(hidden)}")

    # ---- Layer 4 ----
    layer4 = layers.get("layer4", {})
    try:
        bits = _decode_share_bits(svg_text, layer4)
        digest = hashlib.sha256(bits.encode()).hexdigest()
        attr = re.search(r'id="gu-visual-crypto-share"[^>]*data-vc-share-sha256="([0-9a-f]+)"', svg_text)
        if digest != layer4.get("shareBitsSha256"):
            errors.append("Layer 4: visual-cryptography share commitment mismatch")
        elif attr and attr.group(1) != digest:
            errors.append("Layer 4: share attribute commitment mismatch")
        else:
            notes.append(f"Layer 4: visual-cryptography share commitment OK ({bits.count('1')} inked cells of {len(bits)})")
    except Exception as exc:
        errors.append(f"Layer 4: share decode failed: {exc}")

    for n in notes:
        print("  " + n)
    if decrypted is not None and not errors:
        print("Layer 2 decrypted payload:")
        print(json.dumps(decrypted, indent=2, ensure_ascii=False, sort_keys=True))
    if errors:
        print(f"FAIL: seal {seal_path}", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        return 1
    print(f"PASS: seal {seal_path} (layers 1-4 verified)")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify Grokbot University certificates.")
    parser.add_argument("--id", dest="cert_id", help="Verify a single certificate_id")
    parser.add_argument(
        "--index",
        default="VERIFICATION_INDEX.json",
        help="Path to VERIFICATION_INDEX.json (default: VERIFICATION_INDEX.json)",
    )
    parser.add_argument(
        "--seal",
        nargs="?",
        const="assets/logo.svg",
        default=None,
        help="Verify the cryptographic seal SVG (default: assets/logo.svg)",
    )
    parser.add_argument(
        "--pub-key",
        default="keys/examiner_ed25519.pub.pem",
        help="Ed25519 public key for the seal credential (default: keys/examiner_ed25519.pub.pem)",
    )
    parser.add_argument(
        "--aes-key",
        default=None,
        help="Optional AES-256 key for the Layer 2 payload: hex string or file path (or set GU_SEAL_AES_KEY)",
    )
    parser.add_argument(
        "--all",
        action="store_true",
        help="Verify both VERIFICATION_INDEX.json certificates and the seal",
    )
    parser.add_argument(
        "--repo-root",
        default=".",
        help="Repository root containing subject Exam Ledgers (default: current directory)",
    )
    args = parser.parse_args()

    repo_root = pathlib.Path(args.repo_root).resolve()

    seal_requested = args.seal is not None or args.all or args.aes_key is not None
    seal_rc = 0
    if seal_requested:
        seal_path = _resolve(args.seal or "assets/logo.svg", repo_root)
        pub_path = _resolve(args.pub_key, repo_root)
        seal_rc = verify_seal(seal_path, pub_path, args.aes_key)
        if not args.all:
            return seal_rc
    index_path = pathlib.Path(args.index)
    if not index_path.is_absolute():
        index_path = repo_root / index_path

    if not index_path.is_file():
        print(f"FAIL: index file not found: {index_path}", file=sys.stderr)
        return 1

    try:
        data = json.loads(index_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        print(f"FAIL: invalid JSON in {index_path}: {exc}", file=sys.stderr)
        return 1

    if not isinstance(data, list):
        print("FAIL: VERIFICATION_INDEX.json must be a JSON array", file=sys.stderr)
        return 1

    if args.cert_id:
        matches = [e for e in data if isinstance(e, dict) and e.get("certificate_id") == args.cert_id]
        if not matches:
            print(f"FAIL: certificate_id not found in index: {args.cert_id}", file=sys.stderr)
            return 1
        targets = matches
    else:
        targets = data

    if not targets:
        print("OK: VERIFICATION_INDEX.json is valid (0 certificates issued yet).")
        return 0

    failures = 0
    for entry in targets:
        if not isinstance(entry, dict):
            print("FAIL: non-object entry in VERIFICATION_INDEX.json", file=sys.stderr)
            failures += 1
            continue
        cid = entry.get("certificate_id", "<unknown>")
        errs = verify_entry(repo_root, entry)
        if errs:
            failures += 1
            print(f"FAIL: {cid}", file=sys.stderr)
            for err in errs:
                print(f"  - {err}", file=sys.stderr)
        else:
            print(f"PASS: {cid}")

    return 0 if failures == 0 and seal_rc == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
