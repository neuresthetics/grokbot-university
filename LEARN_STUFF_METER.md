# Learn Stuff Meter

**Test everything. Prove what you know.**

A plain-markdown progress tracker for Grokbot University. It measures cumulative certified learning hours across all four primary subjects against an informal, brand-agnostic education ladder, tracks points and cosmetic rewards, maps generic credential equivalents, and runs a Meta-Learning Maximizer to prioritize the highest-yield topics next.

## The Counting Rule

Per the Rules of the House:

```text
Certified Hours = Material Reviewed + Grokbot-Administered Test + PASS Recorded in Exam Ledger
```

- Reading, listening, watching, or taking notes alone adds **0 hours** and **0 points** to the meter.
- An exam result of `FAIL` or `Diagnostic` adds **0 hours** and **0 points** (retakes are unlimited with fresh questions).
- Hours and points are credited **only** after a topic passes a strict Pass/Fail Grokbot-administered exam and that `PASS` is logged in the subject folder's Exam Ledger.
- **Pipeline Gate:** Material in [`00-staging/`](00-staging/README.md) or any subject's `study-queue/` always counts as **0.0 certified hours**. Hours credit only when a topic passes examination, is logged in the Exam Ledger, and enters `<subject>/exam-bank/`.

## Current Standing

- **Total Certified Hours:** `0.0`
- **Current Tier:** Pre-Certificate (`0.0 / 40 hrs`)
- **Next Milestone:** Trade Certificate (`40.0 hrs` remaining)
- **Points Balance:** `0 pts` (Lifetime: `0 pts`)
- **Active Pass Streak:** `0` (`1.0x` multiplier)
- **Certificate Equivalents Unlocked:** `0 / 16`
- **Active Meter Skin:** `Classic Block` (Default)

```text
Next Rung (Trade Cert · 40 hrs): [░░░░░░░░░░░░░░░░░░░░]   0.0%  (0 / 40 hrs)
Full Ladder (PhD · 5,000 hrs):   [░░░░░░░░░░░░░░░░░░░░]   0.0%  (0 / 5,000 hrs)
```

## Education Ladder

Informal cumulative-hour milestones used for pacing and self-benchmarking (brand-agnostic, not formal credentials or accreditation):

| Tier | Cumulative Hours | Cert Equivalents in Tier | Unlocked | Status | Progress |
| ---- | ---------------: | -----------------------: | -------: | ------ | -------- |
| **Trade Certificate** | 40 | 4 | `0 / 4` | Not started | `0 / 40` (0.0%) |
| **Associate's Equivalent** | 1,000 | 4 | `0 / 4` | Locked | `0 / 1,000` (0.0%) |
| **Bachelor's Equivalent** | 2,500 | 4 | `0 / 4` | Locked | `0 / 2,500` (0.0%) |
| **Master's Equivalent** | 3,500 | 2 | `0 / 2` | Locked | `0 / 3,500` (0.0%) |
| **PhD Equivalent** | 5,000+ | 2 | `0 / 2` | Locked | `0 / 5,000` (0.0%) |

## Certified Hours by Subject

| # | Subject | Priority | Folder | Exams Passed | Certified Hours |
| - | ------- | -------- | ------ | -----------: | --------------: |
| 1 | **Project Management** | Primary | [`01-project-management/`](01-project-management/README.md) | 0 | 0.0 |
| 2 | **Construction Estimating** | Primary | [`02-construction-estimating/`](02-construction-estimating/README.md) | 0 | 0.0 |
| 3 | **Contractor Business Finance** | Primary | [`03-contractor-business-finance/`](03-contractor-business-finance/README.md) | 0 | 0.0 |
| 4 | **Sales and Client Communication** | Primary | [`04-sales-and-client-communication/`](04-sales-and-client-communication/README.md) | 0 | 0.0 |
| — | **Total** | — | — | **0** | **0.0** |


> **Scope note:** Restoration Science is cut from the active curriculum (may be revisited later as a recertification track, not active).

## Points and Rewards

Points reward exam volume, difficulty, and consistency. Points **never** buy certified hours or bypass exams—they redeem strictly for cosmetic upgrades to this meter.

### Base Points per Passed Exam

| Exam Format | What It Tests | Base Points |
| ----------- | ------------- | ----------: |
| **Cold-Recall** | Definitions, clauses, formulas, and concepts with no notes | 100 pts |
| **Drill** | Timed calculations (CPM/float, takeoffs, margins, cash flow) | 150 pts |
| **Scenario** | Live walkthrough of field/client/sub tradeoffs under pressure | 200 pts |
| **Applied** | End-to-end artifact or multi-part problem (schedule, bid, P&L) | 250 pts |

### Bonus Multipliers

Multipliers stack multiplicatively on a passed exam (`Awarded = Base × Streak × Cross-Subject`), rounded to the nearest whole point. Any `FAIL` resets the Pass Streak to `0`.

| Bonus Type | Trigger | Multiplier |
| ---------- | ------- | ---------: |
| **Streak · Warm** | 3–4 consecutive `PASS` results | `1.25x` |
| **Streak · Hot** | 5–9 consecutive `PASS` results | `1.50x` |
| **Streak · Unstoppable** | 10+ consecutive `PASS` results | `2.00x` |
| **Cross-Subject · Duo** | `PASS` in 2 different subjects within 7 days | `1.20x` |
| **Cross-Subject · Triad+** | `PASS` in 3+ different subjects within 7 days | `1.35x` |

### Cosmetic Meter Upgrades (Reward Shop)

| Upgrade | Cost | Effect | Status |
| ------- | ---: | ------ | ------ |
| **Steel Bar Skin** | 300 pts | Switches ASCII meter bars to `[=====>----]` steel-beam style | Locked |
| **Blueprint Bar Skin** | 500 pts | Switches ASCII meter bars to `[▓▓▓▓▓░░░░░]` blueprint grid style | Locked |
| **Custom Rank Title** | 750 pts | Adds a custom callsign/title to **Current Standing** | Locked |
| **Ledger Trophy Banner** | 1,200 pts | Adds an ASCII trophy header for each completed subject | Locked |
| **Golden Dean's Seal** | 2,500 pts | Adds a custom ASCII seal block to the top of the meter | Locked |

## Certificate Inventory

Maps each ladder tier to generic, brand-agnostic credential equivalents that fit inside that hour bracket. These are **self-study benchmarks only**—crossing a threshold marks the study-equivalent as unlocked in this tracker, not an officially issued license or certification.

### Tier 1 · Trade Certificate (40 cumulative hrs — `0 / 4` unlocked)

| Credential Equivalent | Typical Scope / Level | Primary Subject Mapping | Threshold | Status |
| --------------------- | --------------------- | ----------------------- | --------: | ------ |
| **Entry Trade Cert · Jobsite Planning & Safety** | Core field planning & site rules (~20 hrs) | `01-project-management/` | 20 hrs | Locked |
| **Entry Trade Cert · Takeoff & Scope Basics** | Foundational quantity takeoffs (~30 hrs) | `02-construction-estimating/` | 30 hrs | Locked |
| **Entry Trade Cert · Job Costing Basics** | Direct costs, margin, and markup (~40 hrs) | `03-contractor-business-finance/` | 40 hrs | Locked |
| **Entry Trade Cert · Client Discovery Basics** | Clear scoping and expectation setting (~40 hrs) | `04-sales-and-client-communication/` | 40 hrs | Locked |

### Tier 2 · Associate's Equivalent (1,000 cumulative hrs — `0 / 4` unlocked)

| Credential Equivalent | Typical Scope / Level | Primary Subject Mapping | Threshold | Status |
| --------------------- | --------------------- | ----------------------- | --------: | ------ |
| **Associate-Level Cert · Project Coordination** | Planning, WBS, and scheduling basics | `01-project-management/` | 150 hrs | Locked |
| **Associate-Level Cert · Construction Estimating** | Takeoffs, assemblies, and pricing | `02-construction-estimating/` | 350 hrs | Locked |
| **Associate-Level Cert · Contractor Job Costing** | WIP, margins, and cash flow basics | `03-contractor-business-finance/` | 650 hrs | Locked |
| **Associate-Level Cert · Consultative Sales** | Discovery, scoping, and clear proposals | `04-sales-and-client-communication/` | 1,000 hrs | Locked |

### Tier 3 · Bachelor's Equivalent (2,500 cumulative hrs — `0 / 4` unlocked)

| Credential Equivalent | Typical Scope / Level | Primary Subject Mapping | Threshold | Status |
| --------------------- | --------------------- | ----------------------- | --------: | ------ |
| **Professional Certification · Project Management** | Full lifecycle PM, contracts, and risk | `01-project-management/` | 1,400 hrs | Locked |
| **Professional Certification · Construction Estimating** | Full commercial/residential bid defense | `02-construction-estimating/` | 1,800 hrs | Locked |
| **Professional Certification · Contractor Finance** | Financial statements, overhead, surety | `03-contractor-business-finance/` | 2,150 hrs | Locked |
| **Professional Certification · Construction Operations** | Multi-project delivery, claims, clients | `01-project-management/` + `04` | 2,500 hrs | Locked |

### Tier 4 · Master's Equivalent (3,500 cumulative hrs — `0 / 2` unlocked)

| Credential Equivalent | Typical Scope / Level | Primary Subject Mapping | Threshold | Status |
| --------------------- | --------------------- | ----------------------- | --------: | ------ |
| **Master's Equivalent · Cost & Scheduling Engineering** | Forensic scheduling & cost control | `01` + `02` + `03` | 3,000 hrs | Locked |
| **Master's Equivalent · Executive Contracting** | Multi-crew P&L, strategy, client trust | `01`–`04` combined | 3,500 hrs | Locked |

### Tier 5 · PhD Equivalent (5,000+ cumulative hrs — `0 / 2` unlocked)

| Credential Equivalent | Typical Scope / Level | Primary Subject Mapping | Threshold | Status |
| --------------------- | --------------------- | ----------------------- | --------: | ------ |
| **Doctoral Equivalent · Systems & Operations Research** | Original playbooks & field systems | `01`–`04` combined | 4,250 hrs | Locked |
| **Grokbot University Fellow (5,000+ hrs)** | Cross-domain mastery + meta-data | All 4 primary subjects | 5,000 hrs | Locked |

## Meta-Learning Maximizer

A repeatable review routine run against all four subject Exam Ledgers to identify which **unstudied topics**, if learned and passed next, unlock the most new certificate equivalents and ladder progress per hour invested.

### Maximizer Scoring Routine

Run after every 3 passed exams (or at the start of each study week):

1. **Scan all four active Exam Ledgers** (`01` through `04`) for completed topics, failed attempts, and logged meta-learning bottlenecks.
2. **List candidate unstudied topics** from active syllabi and estimate hours required to pass cleanly (`Est. Hours`), adjusted upward if the topic hits a logged bottleneck (e.g., calculation speed or contract-clause recall).
3. **Count unlocks per topic**:
   - `Cert Weight`: how many locked Certificate Equivalents the topic directly advances or unlocks.
   - `Cross-Subject Synergy`: bonus (`+0.5`) if the topic unlocks a cross-subject multiplier or bridges two primary folders (e.g., `01-project-management` + `02-construction-estimating`).
4. **Rank by Unlock Yield**:
   ```text
   Unlock Yield = (Cert Weight + Cross-Subject Synergy) / Est. Hours
   ```
5. **Surface the Top 3** in the queue below so the next study block always targets the highest return per hour.

### Top-Yield Next Topics Queue

| Rank | Subject | Unstudied Topic | Est. Hours | Certs / Tiers Advanced | Unlock Yield | Why Now |
| ---: | ------- | --------------- | ---------: | ---------------------- | -----------: | ------- |
| 1 | `01-project-management/` | Module 01: PM Role, Delivery & Contracts | 4.0 | Trade Cert / Associate / Pro PM path | High | Syllabus ready; unlocks #1 priority track |
| 2 | `01-project-management/` | Module 02: Scoping & WBS | 4.0 | Associate PM / Estimating bridge | High | Bridges `01` into `02-construction-estimating/` |
| 3 | `01-project-management/` | Module 03: Scheduling, CPM & Float | 6.0 | Associate / Pro PM / Master's path | High | Core drill skill; high cross-cert leverage |

## Meta-Learning Log

Track *how* learning happens across exams—recall patterns, calculation speed, framing bottlenecks, what sticks vs. what slips, topic-level **decay rates**, and adjustments that accelerate future passes.

**Spaced-Repetition Refresh Rule:** After every `PASS`, schedule short cold-recall refresh probes at expanding intervals calibrated to that topic's observed decay rate below (`Fast` = probe sooner, `Moderate` = standard expansion, `Slow` = wider spacing). Refresh probes are lighter than the original exam but remain strictly **Pass / Fail**; a miss resets the interval and flags the topic for targeted review.

| Date | Subject | Exam / Drill | Study Time (Review) | Exam Time (Cold Test) | Pattern Observed (Recall · Speed · Framing) | What Stuck / What Slipped | Decay Rate & Next Probe | Adjustment for Next Session |
| ---- | ------- | ------------ | ------------------: | --------------------: | ------------------------------------------- | ------------------------- | ----------------------- | --------------------------- |
| 2026-12-26 | `01-project-management/` | PMBOK Five Process Groups (`v1 → v2`, voice) | Unlogged | Unlogged | Cold-recall failed on abstract middle phases (2–4), recovered fast once anchored to restoration/field operations language; learns cleanly by repetition after first success | Stuck: Initiating, Closing, operational spine (`Authorize/Plan/Build/Check/Hand Off`). Slipped on `v1`: Planning (Estimate+Budget+Timeline), Executing, Monitoring & Controlling (Actuals vs. Plan + Change Control) | `Fast → Moderate` · First refresh probe in 2–3 days | Anchor new terminology to field-operations language up front, then drill cold-recall repetitions after first clean pass |

### Meta-Learning Notes & Open Design Questions

- **2026-12-26 · Raw Transcript Value Thesis (Evidence Weight):** A raw, two-sided timestamped conversational feed carries the highest evidentiary weight—much like timestamped field documentation—because it is hard to fake and preserves the full teach-then-test loop in one unbroken stream.
  - **Open Design Question:** Whether and how to store raw voice transcripts **privately** (outside this public repo) as the canonical primary record—potentially anchored here via a SHA-256 hash or Merkle leaf—while the public repo continues to hold clean structured extracts, Exam Ledger rows, and selective-disclosure proofs.
- **2026-12-26 · Speech-Pattern Metacognition (Voice Exams):** Observed increasing awareness of `"um"` frequency and stuttering during live voice exams, along with an important delivery confound: pauses are sometimes filled deliberately to keep the voice examiner from jumping in mid-thought. Worth tracking over future sessions whether awareness reduces filler frequency, and separating genuine recall hesitation from turn-taking floor-holding when judging fluency.
- **2026-12-26 · Strategy — Latent-Word Compression:** Compressing multi-word phase labels into uniform single-word recall hooks (e.g., `"Monitoring"` as the five-hook mnemonic for `"Monitoring and Controlling"`) while holding the remaining concepts (`Controlling`, change control, actuals vs. plan) in non-verbalized conscious awareness. Prioritizes fast principle-level retrieval for managing projects over verbatim recitation; the deliberate tradeoff is requiring **expansion-on-demand** when speaking with external examiners or formal tests.
- **2026-12-26 · Open Design Question — "Cleaned-Raw Feed" Proposal:** Keep the full two-sided timestamped conversation, lightly strip stutters and verbal fillers (`"um"`, floor-holding pauses), and leave all substantive content—including both wrong and right answers—completely untouched so **attempt counts per concept** stay countable and the log shows how reasoning actually unfolds.
  - **Unresolved Tension (for Jason to decide):** The earlier **Raw Transcript Value Thesis** argues that untouched rawness is what makes a feed hard to fake. Does lightly cleaning stutters/fillers weaken that tamper-evidence property, or should the unedited raw stream stay private with its SHA-256 hash anchored alongside the cleaned-raw feed?
  - **2026-12-26 Decision (Private Companion Repo Live):** Opened `neuresthetics/grokbot-university-private` (private GitHub repository) to store unedited raw transcripts and voice artifacts with third-party GitHub commit timestamps (`raw-transcripts/01–04`, `voice-artifacts/`, and `HASH_ANCHORS.json`), pairing private untouched primary records with public Cleaned-Raw Feeds anchored by SHA-256 digest.

## Update Protocol

After every `PASS` recorded in a subject's Exam Ledger:
1. Add the certified hours to **Certified Hours by Subject** and recompute **Total Certified Hours**, **Current Standing**, and the **Education Ladder**.
2. Award **Points** (`Base × Streak × Cross-Subject`), update the active pass streak, and mark any newly crossed **Certificate Inventory** items unlocked.
3. Log at least one concrete observation—and an initial **Decay Rate & Next Probe** interval—in the **Meta-Learning Log**.
4. Every 3 passes (or weekly), re-run the **Meta-Learning Maximizer** routine to refresh the Top-Yield Next Topics Queue.
