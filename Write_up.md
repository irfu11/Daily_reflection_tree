# Design Write-Up — Daily Reflection Tree

## 1. Why These Questions Were Chosen

The hardest constraint in this assignment is also the most important one: **no free text**. Every question must surface a psychological spectrum through a small set of fixed options. That means each option must be honest — genuinely representative of a real thing a person might feel — rather than a leading choice that telegraphs the "right answer."

I spent significant time on the opening question for each axis precisely because it sets the emotional register. Rather than asking "Did you have a growth mindset today?" (which is leading and immediately puts people on guard), I asked "If today had a texture, what would it be?" This surfaces the employee's felt experience without any moral framing. Someone who answers "heavy" is not penalized — they're routed to questions that meet them where they are.

For Axis 1 (Locus), I designed two parallel question paths that converge. The key was that the "rough/heavy" path needed questions just as honest as the "smooth/patchy" path — someone having a bad day can still demonstrate internal locus ("I found what I could control") or external locus ("I felt stuck"). Locus of control is not the same as a good day.

For Axis 2 (Orientation), the hardest design challenge was making entitlement visible to the person holding it. Psychological entitlement (Campbell et al., 2004) is by definition invisible from the inside — entitled people genuinely believe they deserve what they expect. So the question "If your work went completely unnoticed, how would that feel?" was designed to surface this without accusation. It's a counterfactual that reveals what's driving the motivation.

For Axis 3 (Radius), I followed Batson's (2011) distinction between sympathy and perspective-taking. The options on A3_Q2 deliberately widen in scale — from "own deliverable" to "end user" — because self-transcendence (Maslow, 1969) is not binary; it's a gradient of concern.

---

## 2. How the Decision Logic Works

The tree uses a **signal tally system**. Each question option that bears a `signal` field increments a counter in the session state when selected. Decision nodes then read these tallies and route accordingly.

**Example (Axis 1):**
- A1_Q1_HIGH: options "prep" and "adapt" carry `axis1:internal`; "luck" and "others" carry `axis1:external`
- A1_Q2: options "acted" and "consulted" carry `axis1:internal`; "delayed" and "passive" carry `axis1:external`
- A1_D2 reads the tally: `internal ≥ 2` → VICTOR path; `mixed` → DEVELOPING; `external ≥ 2` → VICTIM

This means a person who answered "luck" (external) but "made the call" (internal) routes to the DEVELOPING reflection — which is the honest, nuanced read of a mixed day. The tree doesn't flatten complexity.

**Branching trade-offs made:**
- I chose 4 options per question (not 3 or 5) to create genuine distinction without overwhelming. Two options per axis feel binary; five feel like a survey.
- Decision nodes are invisible to the employee — they see only questions and reflections. This preserves the conversational feel.
- Reflections use string interpolation (e.g., `{A1_OPEN.answer}`) to echo the employee's own words back. This is a known technique in motivational interviewing — people trust their own language more than externally imposed language.

---

## 3. How the Three Axes Are Measured

| Axis | Spectrum | Measured By | Signal Tags |
|------|----------|-------------|-------------|
| Locus | Victim ↔ Victor | 2 questions × 2 signals each = max 4 signals | `axis1:internal` / `axis1:external` |
| Orientation | Entitlement ↔ Contribution | 3 questions × 1 signal each = max 3 signals | `axis2:contribution` / `axis2:entitlement` |
| Radius | Self ↔ Others | 3 questions × 1 signal each = max 3 signals | `axis3:self` / `axis3:others` |

The dominant pole at each axis decision node is the one with the higher tally. Ties route to "developing/mixed" — the honest middle ground.

---

## 4. Psychological Concepts Used

- **Locus of Control (Rotter, 1954):** Internal vs external attribution of outcomes. Questions distinguish between "I shaped this" and "this happened to me."
- **Growth Mindset (Dweck, 2006):** The belief that ability is developed through effort. Surfaced through "what do you credit when things go well?" — crediting preparation vs. luck is the core Dweck distinction.
- **Psychological Entitlement (Campbell et al., 2004):** A chronic belief that one deserves more than others. Surfaced by testing the response to invisibility — if contribution requires an audience, that reveals the driver.
- **Organizational Citizenship Behavior (Organ, 1988):** Discretionary effort beyond role requirements. The "did you do anything not strictly required?" question directly measures OCB.
- **Self-Transcendence (Maslow, 1969):** The shift from "What do I need?" to "What does the world need from me?" The widening options in A3_Q2 (self → team → colleague → end user) map this gradient.
- **Perspective-Taking (Batson, 2011):** Cognitive empathy — imagining another's experience. A3_Q1 tests whether the employee's perceptual field includes other people's states, not just their own.

---

## 5. How Determinism Is Preserved

The entire system operates as a **state machine with lookup tables**:

1. **Fixed options only.** No free-text field exists in any question node. Every possible answer is enumerated at design time.
2. **Explicit signal mappings.** Every option either has a signal or does not. There is no inference, interpretation, or classification. "prep" → `axis1:internal` is a hardcoded fact.
3. **Condition-based routing.** Decision nodes use simple integer comparisons on tallies (`internal >= 2`). No probability. No weight. No model.
4. **Template-based reflection text.** Reflection and summary nodes use string interpolation from the stored answer map — `{A1_OPEN.answer}` is a direct lookup, not generation.
5. **12 deterministic summary outcomes.** The SUMMARY node's closing reflection is drawn from a 12-entry lookup table keyed by `axis1.dominant + axis2.dominant + axis3.dominant`. Every combination maps to exactly one pre-written paragraph.

Given identical input selections, the system produces identical output. Always.

---

## 6. What I Would Improve With More Time

1. **Richer branching within axes.** Currently, Axis 1 has two entry paths (high/low) that converge at A1_Q2. With more nodes, I'd keep the paths separate and ask different follow-up questions depending on which path was taken — making the conversation feel more personalized without any AI.

2. **Axis cross-referencing.** The summary currently uses the dominant pole from each axis independently. A richer version would detect meaningful *combinations* — e.g., "internal locus + entitlement" is a specific profile (high agency, but self-serving) that deserves a tailored insight different from generic "internal+entitlement."

3. **Longitudinal state.** If the tree is run daily, trends become visible. An employee who routes to VICTIM three days in a row is experiencing something different from someone who varies. A streak-aware summary node could surface this without any AI.

4. **Question rotation.** The current tree uses the same questions every session. A question bank with rotation rules (same axis, different surface question) would prevent habituation and keep the reflection honest over weeks.

5. **Localization and tone calibration.** The current tone is calibrated for a thoughtful, mid-career professional. The options and reflections would need different framing for entry-level employees, senior leaders, or cross-cultural contexts.