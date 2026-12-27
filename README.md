<p align="center">
  <img src="assets/logo.svg" alt="Grokbot University" width="640" />
</p>

# Grokbot University

**Test everything. Prove what you know.**

Grokbot University is a personal, self-directed ultralearning project inspired by Scott Young's *Ultralearning*. It is not a business, a school, or a product—just a public syllabus, progress meter, and machine-verifiable exam ledger for systematically mastering practical domains with an AI examiner keeping score.

## Rules of the House

1. **What counts as "learned":**
   ```text
   Learned = Material Reviewed + Grokbot-Administered Test + Pass Recorded
   ```
   Reading a book, watching a lecture, or nodding along does **not** count. Nothing is marked learned—and zero certified hours are credited—until it is tested and logged in the subject's Exam Ledger.
2. **Exam format:** Tests are administered by Grokbot over **voice or text** (cold-recall questions, timed drills, scenario walkthroughs, and applied problems).
3. **Strict scoring:** Every exam is **Pass / Fail**. No partial credit, no curving, and no self-graded vibes.
4. **Retakes:** Unlimited. Failed topics get targeted review and a fresh, versioned draw of questions until they pass cleanly.

## Curriculum (In Priority Order)

| # | Subject | Priority | Folder | Status |
| - | ------- | -------- | ------ | ------ |
| 1 | **Project Management** | Primary | [`01-project-management/`](01-project-management/README.md) | Syllabus drafted |
| 2 | **Construction Estimating** | Primary | [`02-construction-estimating/`](02-construction-estimating/README.md) | Syllabus in progress |
| 3 | **Contractor Business Finance** | Primary | [`03-contractor-business-finance/`](03-contractor-business-finance/README.md) | Syllabus in progress |
| 4 | **Sales and Client Communication** | Primary | [`04-sales-and-client-communication/`](04-sales-and-client-communication/README.md) | Syllabus in progress |

> **Scope note:** Only the four primary subjects above are active. Restoration Science was removed from the active curriculum and may be revisited later as a standalone recertification track.

## Repository Map

| Path | Role |
| ---- | ---- |
| [`00-staging/`](00-staging/README.md) | Raw source notes and [`NEGOTIATION_LOG.md`](00-staging/NEGOTIATION_LOG.md) gating what enters official curriculum |
| `01`–`04` subject folders | Syllabus, `study-queue/` (ready to learn), versioned `exam-bank/` (passed), and Exam Ledger |
| [`grokking/`](grokking/README.md) | Ultralearning methodology research base (psychology levers, memory systems, meta-cognition, seed sources) |
| [`LEARN_STUFF_METER.md`](LEARN_STUFF_METER.md) | Cumulative certified hours, brand-agnostic education ladder, points/rewards, Meta-Learning Log, and Maximizer |
| [`CERTIFICATE_TEMPLATE.md`](CERTIFICATE_TEMPLATE.md) | Printable certificate template with cryptographic Registry ID (`GU-YYYY-UUID4_4-SHA256_12`) |
| [`VERIFICATION_INDEX.json`](VERIFICATION_INDEX.json) & [`verify.py`](verify.py) | Machine-readable certificate index and zero-dependency SHA-256 + Exam Ledger verifier |
| `neuresthetics/grokbot-university-private` *(private)* | Companion private repo holding unedited raw transcripts, voice artifacts, third-party GitHub commit timestamps, and `HASH_ANCHORS.json` SHA-256 anchors paired with public Cleaned-Raw Feeds |

## Meta-Learning Principle

Test logs are training data on *how* learning happens. By separating review time from cold-test performance and logging recall patterns, calculation speed, and framing bottlenecks in [`LEARN_STUFF_METER.md`](LEARN_STUFF_METER.md), each pass sharpens the study levers for the next one.

## Design Rationale

1. **Brand-Agnostic Cumulative-Hour Ladder.** [`LEARN_STUFF_METER.md`](LEARN_STUFF_METER.md) tracks cumulative certified hours against generic scope tiers—Trade Certificate (40 hrs), Associate's (1,000), Bachelor's (2,500), Master's (3,500), and PhD (5,000+)—benchmarking depth across domains without brand endorsements or formal accreditation.
2. **No Pass, No Hours.** `Certified Hours = Material Reviewed + Grokbot-Administered Test + PASS Recorded`. Passive consumption creates the illusion of competence; locking hours and points behind uncurved Pass/Fail exams keeps the meter honest.
3. **Hybrid Pre-Generation.** Syllabi, mental models, and study-queue outlines are curated up front for coherence, while drills, math problems, and scenario walkthroughs are generated live so retakes stay fresh and cannot be memorized.
4. **Gated Ingestion Pipeline.** Raw notes land in [`00-staging/`](00-staging/README.md), are explicitly sorted in [`NEGOTIATION_LOG.md`](00-staging/NEGOTIATION_LOG.md) (**Official Curriculum**, **Background Reference**, or **Rejected**), and move into `<subject>/study-queue/`. Nothing leaves a `study-queue/` without becoming **Learned** or **Rejected**, and nothing enters `<subject>/exam-bank/` without a recorded `PASS`.
5. **Cryptographic Certificate IDs.** Each certificate carries a Registry ID (`GU-YYYY-UUID4_4-SHA256_12`) pairing a UUID v4 with a 12-hex-char SHA-256 digest of `subject|topic|exam_type|certified_hours|date|ledger_reference` for tamper-evident credibility.
6. **Independent Machine Verification.** [`VERIFICATION_INDEX.json`](VERIFICATION_INDEX.json) and [`verify.py`](verify.py) let any person or AI parser recompute hashes and verify matching `PASS` rows in the Exam Ledgers automatically (exit `0` only on full match).
7. **Four-Subject Focus.** Active study is locked strictly to Project Management, Construction Estimating, Contractor Business Finance, and Sales and Client Communication; Restoration Science is cut from active scope.
8. **Day-One Cold Pre-Test (Placement over Repetition).** Each subject starts with a cold-recall baseline pre-test to establish a real zero point and skip straight to examination on modules already mastered.
9. **Versioned Exam Banks (`v1`, `v2`, ...).** Every question set—especially retakes—is versioned in `<subject>/exam-bank/` to prove retakes are fresh draws rather than recycled questions.
10. **Separate Study Time vs. Exam Time.** Logging review sessions separately from cold tests exposes the review-to-pass ratio so weak retention triggers a lever change rather than blindly adding hours.
11. **Module Versioning & Non-Destructive History.** Every subject module carries a version tag tied to its underlying source material. When standards, codes, or field practices update, the module bumps to a new version and prior `PASS` records are marked **Superseded** rather than deleted—preserving the complete Exam Ledger as an auditable long-term growth curve.
12. **Decay-Tuned Spaced-Repetition Refreshes.** After passing a topic, short cold-recall refresh probes are scheduled at expanding intervals calibrated to that topic's observed decay rate in the Meta-Learning Log (fast-fading topics are probed sooner; durable ones stretch further out). Refresh probes are lighter than the initial exam but remain strictly **Pass / Fail**.
13. **Private Raw Archive + Public Cleaned-Raw Feeds.** Unedited two-sided voice/exam transcripts and voice artifacts live in the private companion repository `neuresthetics/grokbot-university-private` for third-party GitHub commit timestamps and privacy, while public Cleaned-Raw Feeds (stutters/fillers lightly trimmed, all wrong and right answers and attempt counts preserved) live in `<subject>/exam-bank/` anchored to the private raw stream by SHA-256 digest.

## MINDSPACE Attribution & Use

Grokbot University draws on the **MINDSPACE** behavioral-insights framework (Messenger, Incentives, Norms, Defaults, Salience, Priming, Affect, Commitments, Ego) to inform adherence and study design in [`grokking/`](grokking/README.md).

- **Source Attribution:** Dolan, P., Hallsworth, M., Halpern, D., King, D., & Vlaev, I. (2010). *MINDSPACE: Influencing behaviour through public policy*. Institute for Government and the UK Cabinet Office.
- **Notice:** Referenced and adapted for personal educational research with attribution in accordance with UK public-sector reuse / Open Government Licence requirements. Grokbot University is independent and not affiliated with or endorsed by the Institute for Government or the UK Cabinet Office.
