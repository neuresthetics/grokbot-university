# 00 · Staging & Curriculum Ingestion Pipeline

Raw material gathered from web searches, books, standards, and field exploration lands here first as source notes before it is allowed to become official Grokbot University curriculum.

## Pipeline Flow

```text
00-staging/sources/  (Raw source notes)
        │
        ▼
00-staging/NEGOTIATION_LOG.md  (Jason + Grokbot agree on disposition)
        ├──► Official Curriculum ──► <subject>/study-queue/
        ├──► Background Reference ──► Noted in subject README (0 certified hrs)
        └──► Rejected ─────────────► Logged & archived (never enters curriculum)
        │
        ▼  (Material Reviewed + Grokbot-Administered Test + PASS in Exam Ledger)
<subject>/exam-bank/  +  Certified Hours credited in LEARN_STUFF_METER.md
```

## Hard Gate Rules

1. **Staging is not curriculum.** Notes in `00-staging/sources/` earn **0 certified hours** and are never tested for credit until negotiated and moved into a subject's `study-queue/`.
2. **Every item is negotiated.** Promotion from staging requires an agreed entry in [`NEGOTIATION_LOG.md`](NEGOTIATION_LOG.md) stating whether the material becomes **Official Curriculum**, **Background Reference**, or **Rejected**.
3. **No silent exits from the Study Queue.** Nothing leaves `<subject>/study-queue/` without one of two explicit outcomes:
   - **Learned:** reviewed, tested by Grokbot, logged as `PASS` in the subject's Exam Ledger, and promoted to `<subject>/exam-bank/`.
   - **Rejected:** explicitly dropped with a reason recorded in `NEGOTIATION_LOG.md`.
4. **No unverified entry into the Exam Bank.** Nothing enters `<subject>/exam-bank/` without a recorded `PASS` in that subject's Exam Ledger. This directly enforces the [`LEARN_STUFF_METER.md`](../LEARN_STUFF_METER.md) counting rule:
   ```text
   Certified Hours = Material Reviewed + Grokbot-Administered Test + PASS Recorded in Exam Ledger
   ```
   Items in `00-staging/` and `study-queue/` always contribute **0.0 certified hours**; hours credit only at the moment a topic passes and enters `exam-bank/`.
