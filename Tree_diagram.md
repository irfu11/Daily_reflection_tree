# Daily Reflection Tree — Visual Diagram

## Full Mermaid Flowchart

```mermaid
flowchart TD
    START([🌙 START\nGood evening. Let's begin.])
    START --> A1_OPEN

    %% ─── AXIS 1: LOCUS ──────────────────────────────────────────
    A1_OPEN[/A1_OPEN — QUESTION\nIf today had a texture, what would it be?\nsmooth • rough • patchy • heavy/]
    A1_OPEN --> A1_D1

    A1_D1{A1_D1 — DECISION\nsmooth or patchy?\nor rough or heavy?}
    A1_D1 -->|smooth or patchy| A1_Q1_HIGH
    A1_D1 -->|rough or heavy| A1_Q1_LOW

    A1_Q1_HIGH[/A1_Q1_HIGH — QUESTION\nWhen something went well, what do you credit?\nPrep • Adapted • Luck • Others/]
    A1_Q1_LOW[/A1_Q1_LOW — QUESTION\nWhen things got difficult, first instinct?\nControl • Push through • Stuck • Why me/]

    A1_Q1_HIGH --> A1_Q2
    A1_Q1_LOW --> A1_Q2

    A1_Q2[/A1_Q2 — QUESTION\nYou had to make a call today. What did you do?\nMade the call • Consulted • Delayed • Let it decide/]
    A1_Q2 --> A1_D2

    A1_D2{A1_D2 — DECISION\naxis1 tally:\ninternal ≥ 2 ?\nor mixed?\nor external ≥ 2 ?}
    A1_D2 -->|internal ≥ 2| A1_R_VICTOR
    A1_D2 -->|mixed 1:1| A1_R_DEVELOPING
    A1_D2 -->|external ≥ 2| A1_R_VICTIM

    A1_R_VICTOR[A1_R_VICTOR — REFLECTION\nYou stayed in the driver's seat today.]
    A1_R_DEVELOPING[A1_R_DEVELOPING — REFLECTION\nToday had both — moments where you drove,\nand moments where the current took you.]
    A1_R_VICTIM[A1_R_VICTIM — REFLECTION\nA lot of today felt like it was happening to you.\nWhere was your hand in today's story?]

    A1_R_VICTOR --> BRIDGE_1_2
    A1_R_DEVELOPING --> BRIDGE_1_2
    A1_R_VICTIM --> BRIDGE_1_2

    %% ─── BRIDGE 1→2 ─────────────────────────────────────────────
    BRIDGE_1_2([BRIDGE_1_2\nFrom how you handled things\n→ to what you gave.])
    BRIDGE_1_2 --> A2_OPEN

    %% ─── AXIS 2: ORIENTATION ────────────────────────────────────
    A2_OPEN[/A2_OPEN — QUESTION\nThink of one interaction. Which best describes it?\nHelped • Taught • Unrecognized • Transactional/]
    A2_OPEN --> A2_Q1

    A2_Q1[/A2_Q1 — QUESTION\nIf your work went completely unnoticed today, how would that feel?\nFine • A bit flat • Demotivating • Frustrated/]
    A2_Q1 --> A2_Q2

    A2_Q2[/A2_Q2 — QUESTION\nDid you do anything today that wasn't strictly required?\nNoticed a gap • Stayed late • Stayed in lane • Already giving too much/]
    A2_Q2 --> A2_D1

    A2_D1{A2_D1 — DECISION\naxis2 tally:\ncontribution ≥ 3 ?\nor mixed?\nor entitlement ≥ 3 ?}
    A2_D1 -->|contribution ≥ 3| A2_R_CONTRIBUTION
    A2_D1 -->|mixed| A2_R_BALANCED
    A2_D1 -->|entitlement ≥ 3| A2_R_ENTITLEMENT

    A2_R_CONTRIBUTION[A2_R_CONTRIBUTION — REFLECTION\nYou were giving today — not transactionally,\nbut genuinely.]
    A2_R_BALANCED[A2_R_BALANCED — REFLECTION\nToday you held a reasonable balance.\nWhat made the difference in the giving moments?]
    A2_R_ENTITLEMENT[A2_R_ENTITLEMENT — REFLECTION\nThe need for recognition can quietly shape\nwhat you're willing to do.]

    A2_R_CONTRIBUTION --> BRIDGE_2_3
    A2_R_BALANCED --> BRIDGE_2_3
    A2_R_ENTITLEMENT --> BRIDGE_2_3

    %% ─── BRIDGE 2→3 ─────────────────────────────────────────────
    BRIDGE_2_3([BRIDGE_2_3\nFrom what you gave\n→ to who you were aware of.])
    BRIDGE_2_3 --> A3_OPEN

    %% ─── AXIS 3: RADIUS ─────────────────────────────────────────
    A3_OPEN[/A3_OPEN — QUESTION\nToday's biggest challenge — who came to mind?\nJust me • My team • A specific colleague • End user/]
    A3_OPEN --> A3_Q1

    A3_Q1[/A3_Q1 — QUESTION\nDid you notice anyone struggling today?\nChecked in • Noticed but busy • Heads-down • Unaware/]
    A3_Q1 --> A3_Q2

    A3_Q2[/A3_Q2 — QUESTION\nWhen you made a decision, how far did your thinking reach?\nOwn deliverable • How it lands • Downstream effect • End impact/]
    A3_Q2 --> A3_D1

    A3_D1{A3_D1 — DECISION\naxis3 tally:\nothers ≥ 3 ?\nor mixed?\nor self ≥ 3 ?}
    A3_D1 -->|others ≥ 3| A3_R_ALTROCENTRIC
    A3_D1 -->|mixed| A3_R_DEVELOPING
    A3_D1 -->|self ≥ 3| A3_R_SELFCENTRIC

    A3_R_ALTROCENTRIC[A3_R_ALTROCENTRIC — REFLECTION\nYour radius was wide today.\nSelf-transcendence as a source of meaning.]
    A3_R_DEVELOPING[A3_R_DEVELOPING — REFLECTION\nMoments of outward awareness — were they\nintentional or accidental?]
    A3_R_SELFCENTRIC[A3_R_SELFCENTRIC — REFLECTION\nToday your circle was tight.\nWas there someone just outside your frame?]

    A3_R_ALTROCENTRIC --> SUMMARY
    A3_R_DEVELOPING --> SUMMARY
    A3_R_SELFCENTRIC --> SUMMARY

    %% ─── SUMMARY + END ──────────────────────────────────────────
    SUMMARY[SUMMARY\nYour reflection for today:\nAxis 1 dominant • Axis 2 dominant • Axis 3 dominant\nInterpolated closing insight]
    SUMMARY --> END

    END([END\nSee you tomorrow.])

    %% ─── STYLES ─────────────────────────────────────────────────
    classDef startEnd fill:#1a1a2e,color:#e0e0e0,stroke:#7b68ee,stroke-width:2px,rx:20
    classDef question fill:#162032,color:#a8d8ea,stroke:#4a9eca,stroke-width:1.5px
    classDef decision fill:#1e1a2e,color:#d4a8ea,stroke:#9b59b6,stroke-width:1.5px,shape:diamond
    classDef reflection fill:#162232,color:#a8eac0,stroke:#27ae60,stroke-width:1.5px
    classDef bridge fill:#1e2a1a,color:#eadca8,stroke:#f39c12,stroke-width:1.5px,rx:10
    classDef summary fill:#2a1a1a,color:#eaa8a8,stroke:#e74c3c,stroke-width:2px

    class START,END startEnd
    class A1_OPEN,A1_Q1_HIGH,A1_Q1_LOW,A1_Q2,A2_OPEN,A2_Q1,A2_Q2,A3_OPEN,A3_Q1,A3_Q2 question
    class A1_D1,A1_D2,A2_D1,A3_D1 decision
    class A1_R_VICTOR,A1_R_DEVELOPING,A1_R_VICTIM,A2_R_CONTRIBUTION,A2_R_BALANCED,A2_R_ENTITLEMENT,A3_R_ALTROCENTRIC,A3_R_DEVELOPING,A3_R_SELFCENTRIC reflection
    class BRIDGE_1_2,BRIDGE_2_3 bridge
    class SUMMARY summary
```

---

## ASCII Bullet Hierarchy (Alternate View)

```
START
│
├── A1_OPEN [question] "If today had a texture, what would it be?"
│   │   smooth / patchy ──────────────────────────────┐
│   │   rough / heavy ──────────────────────────────┐ │
│   └── A1_D1 [decision]                            │ │
│           │                                       │ │
│           ├── A1_Q1_HIGH [question] ◄─────────────┘ │
│           │   "When something went well, what do     │
│           │    you credit?"                          │
│           │                                          │
│           └── A1_Q1_LOW [question] ◄────────────────┘
│               "When things got difficult, first
│                instinct?"
│
│   Both paths → A1_Q2 [question]
│   "You had to make a call. What did you do?"
│   └── A1_D2 [decision] (axis1 tally)
│           ├── internal ≥ 2 → A1_R_VICTOR [reflection]
│           ├── mixed      → A1_R_DEVELOPING [reflection]
│           └── external ≥ 2 → A1_R_VICTIM [reflection]
│
│   All reflections → BRIDGE_1_2 [bridge]
│
├── A2_OPEN [question] "One interaction today — best describes it?"
│   └── A2_Q1 [question] "If your work went unnoticed, how would that feel?"
│       └── A2_Q2 [question] "Did you do anything not strictly required?"
│           └── A2_D1 [decision] (axis2 tally)
│                   ├── contribution ≥ 3 → A2_R_CONTRIBUTION [reflection]
│                   ├── mixed           → A2_R_BALANCED [reflection]
│                   └── entitlement ≥ 3 → A2_R_ENTITLEMENT [reflection]
│
│   All reflections → BRIDGE_2_3 [bridge]
│
├── A3_OPEN [question] "Biggest challenge — who came to mind?"
│   └── A3_Q1 [question] "Did you notice anyone struggling today?"
│       └── A3_Q2 [question] "How far did your thinking reach?"
│           └── A3_D1 [decision] (axis3 tally)
│                   ├── others ≥ 3 → A3_R_ALTROCENTRIC [reflection]
│                   ├── mixed      → A3_R_DEVELOPING [reflection]
│                   └── self ≥ 3  → A3_R_SELFCENTRIC [reflection]
│
│   All reflections → SUMMARY [summary]
│
└── END
```

---

## Node Count Summary

| Node Type  | Count | IDs |
|------------|-------|-----|
| start      | 1     | START |
| question   | 10    | A1_OPEN, A1_Q1_HIGH, A1_Q1_LOW, A1_Q2, A2_OPEN, A2_Q1, A2_Q2, A3_OPEN, A3_Q1, A3_Q2 |
| decision   | 4     | A1_D1, A1_D2, A2_D1, A3_D1 |
| reflection | 9     | A1_R_VICTOR, A1_R_DEVELOPING, A1_R_VICTIM, A2_R_CONTRIBUTION, A2_R_BALANCED, A2_R_ENTITLEMENT, A3_R_ALTROCENTRIC, A3_R_DEVELOPING, A3_R_SELFCENTRIC |
| bridge     | 2     | BRIDGE_1_2, BRIDGE_2_3 |
| summary    | 1     | SUMMARY |
| end        | 2     | END, END_SKIP |
| **TOTAL**  | **29**| |