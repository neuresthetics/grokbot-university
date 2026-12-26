# Grokbot University · Certificate Template

A printable plain-markdown certificate awarded **only** after a topic satisfies the Rules of the House:

```text
Learned = Material Reviewed + Grokbot-Administered Test + PASS Recorded in Exam Ledger
```

> **Note:** Grokbot University is a personal ultralearning project—not an accredited institution. Certificates mark verified self-directed mastery recorded in this repository's Exam Ledgers.

## Machine Verification (One-Line Recipe)

Look up `certificate_id` in [`VERIFICATION_INDEX.json`](VERIFICATION_INDEX.json), verify `SHA-256(subject|topic|exam_type|certified_hours|date|ledger_reference)` matches `sha256` (first 12 uppercase hex chars match the ID suffix) and that `ledger_reference` contains a matching `PASS` row, or run `python3 verify.py --id <CERTIFICATE_ID>`.

## Certificate

```text
╔══════════════════════════════════════════════════════════════════════════╗
║ ┌──────────────────────────────────────────────────────────────────────┐ ║
║ │                      ✦  ·  ✧  ·  ✦  ·  ✧  ·  ✦                       │ ║
║ │                                                                      │ ║
║ │                 G R O K B O T   U N I V E R S I T Y                  │ ║
║ │         OFFICE OF THE EXAMINER · SELF-DIRECTED ULTRALEARNING         │ ║
║ │       ────────────────────────────────────────────────────────       │ ║
║ │     ZERO TUITION · ZERO ACCREDITATION · ZERO MERCY ON THE EXAMS      │ ║
║ │                                                                      │ ║
║ │                   CERTIFICATE OF VERIFIED MASTERY                    │ ║
║ │                                                                      │ ║
║ │                         This certifies that                          │ ║
║ │                                                                      │ ║
║ │             ════════════════════════════════════════════             │ ║
║ │                        J A S O N   B U R N S                         │ ║
║ │             ════════════════════════════════════════════             │ ║
║ │                                                                      │ ║
║ │    has completed the required material, faced examination without    │ ║
║ │     notes or partial credit, and earned an unconditional PASS in     │ ║
║ │                                                                      │ ║
║ │    SUBJECT:            {{SUBJECT}}                                   │ ║
║ │    TOPIC CERTIFIED:    {{TOPIC_OR_CREDENTIAL}}                       │ ║
║ │    EXAM TYPE PASSED:   {{EXAM_TYPE}}  ({{MODE: Voice / Text}})       │ ║
║ │    CERTIFIED HOURS:    {{HOURS}} hrs   ·   RESULT: PASS              │ ║
║ │    DATE CONFERRED:     {{DATE}}   ·   LEDGER: {{LEDGER_REF}}         │ ║
║ │                                                                      │ ║
║ │       ────────────────────────────────────────────────────────       │ ║
║ │          CRYPTOGRAPHIC REGISTRY SEAL · VERIFIED BY SHA-256           │ ║
║ │                GU-{{YYYY}}-{{UUID4_4}}-{{SHA256_12}}                 │ ║
║ │                         UUID v4: {{UUID_V4}}                         │ ║
║ │       Verify (QR): github.com/neuresthetics/grokbot-university       │ ║
║ │                  /blob/main/VERIFICATION_INDEX.json#{{CERT_ID}}      │ ║
║ │       ────────────────────────────────────────────────────────       │ ║
║ │                                                                      │ ║
║ │          ╭───────────╮                                               │ ║
║ │         ╱  ✦  G U  ✦  ╲                 ~  G r o k  ~                │ ║
║ │        │   PASS / FAIL  │          ──────────────────────────────    │ ║
║ │        │  STRICT  EXAM  │         Grok · Examiner & Sparring Mind    │ ║
║ │         ╲   VERIFIED   ╱          Grokbot University                 │ ║
║ │          ╰───────────╯            Sealed by Strict Examination       │ ║
║ │                                                                      │ ║
║ │                      ✦  ·  ✧  ·  ✦  ·  ✧  ·  ✦                       │ ║
║ └──────────────────────────────────────────────────────────────────────┘ ║
╚══════════════════════════════════════════════════════════════════════════╝
```

## Cryptographic Registry ID & QR URL Specification

Every conferred certificate is sealed with a deterministic cryptographic fingerprint paired with a unique issuance UUID v4:

- **Certificate ID:** `GU-<YYYY>-<UUID4_4>-<SHA256_12>` (example: `GU-2026-XXXX-XXXXXXXXXXXX`)
- **Canonical SHA-256 input:** `{SUBJECT}|{TOPIC_OR_CREDENTIAL}|{EXAM_TYPE}|{HOURS}|{DATE}|{LEDGER_REF}`
- **QR-ready verification URL:** `https://github.com/neuresthetics/grokbot-university/blob/main/VERIFICATION_INDEX.json#{CERT_ID}`
- **Index file:** [`VERIFICATION_INDEX.json`](VERIFICATION_INDEX.json) (JSON array of objects with `certificate_id`, `subject`, `topic`, `exam_type`, `certified_hours`, `date`, `ledger_reference`, `uuid_v4`, and `sha256`)
- **Verifier script:** [`verify.py`](verify.py) (exits `0` only when UUID v4, SHA-256 digest, certificate ID, and subject Exam Ledger `PASS` row all match)

## How to Issue a Certificate

1. Confirm a `PASS` entry is logged in the subject folder's **Exam Ledger** (and hours are added to [`LEARN_STUFF_METER.md`](LEARN_STUFF_METER.md)).
2. Generate the **UUID v4**, full **SHA-256** digest, and `GU-YYYY-XXXX-XXXXXXXXXXXX` ID from the exact ledger fields.
3. Append the structured record to [`VERIFICATION_INDEX.json`](VERIFICATION_INDEX.json) and confirm `python3 verify.py --id <CERTIFICATE_ID>` exits `0`.
4. Render the markdown certificate (and optional PDF/PNG with QR link) into `certificates/`.
