# AI Hallucination Guardrails

**System:** Daily Reflection Tree — DT CultureTech Assignment  
**Section:** Mandatory Anti-Hallucination Design Documentation

---

## The Core Problem This Section Addresses

An LLM asked to reflect on someone's day might say:

> "It sounds like you had a really tough day, but remember — every setback is a growth opportunity! You're doing better than you think."

This is hallucination in the soft sense: content that *feels* true and supportive, but is generated without any knowledge of what actually happened. It's also inconsistent — ask the same system the same question tomorrow and you may get a different answer. For a reflection tool, this is a fundamental failure. People need to trust that the mirror they're looking into is accurate, not flattering.

The Daily Reflection Tree eliminates this class of failure entirely. Here is how.

---

## Guardrail 1: Fixed Decision Paths — No Generative Routing

Every possible path through the tree is explicitly defined in the JSON data structure at design time. The agent never decides where to go next — it looks up the answer.

```
Decision node A1_D2:
  IF axis1.internal >= 2 → go to A1_R_VICTOR
  IF axis1.internal == axis1.external → go to A1_R_DEVELOPING
  IF axis1.external >= 2 → go to A1_R_VICTIM
```

There is no "reasoning" about which reflection fits. The condition evaluates. The path executes. An LLM could disagree with this routing — the system cannot. The system has no opinion.

**Hallucination vector closed:** The agent cannot route someone to the wrong reflection because of a misread, a tone assessment, or a pattern it's seen in training data.

---

## Guardrail 2: Predefined Answer Options — No Free Text Classification

Every question node has a closed set of options. The employee selects one. The system records the label and the signal. There is no step where the system reads a user's typed sentence and interprets its meaning.

```json
{
  "options": [
    { "label": "I made the call and moved forward", "value": "acted", "signal": "axis1:internal" },
    { "label": "I let the situation decide for me", "value": "passive", "signal": "axis1:external" }
  ]
}
```

"acted" always means `axis1:internal`. "passive" always means `axis1:external`. These mappings are fixed at design time and encoded in data, not inferred at runtime.

**Hallucination vector closed:** The agent cannot misclassify a user's input. Classification — the step where LLMs most commonly hallucinate — does not exist in the runtime system.

---

## Guardrail 3: No Generative Text at Runtime

All text that the employee sees — questions, reflections, summary paragraphs — is written by a human at design time and stored in the tree data file. The agent renders pre-written strings. It does not compose sentences.

The only "dynamic" content is string interpolation:

```
"A lot of today felt like it was happening to you. 
That {A1_OPEN.answer} day — where was your hand in the story?"
```

`{A1_OPEN.answer}` is a direct dictionary lookup from the stored answer map. The agent replaces the placeholder with the stored string. No language model is involved.

**Hallucination vector closed:** The agent cannot invent encouragement, fabricate a psychological insight, or generate a reflection that contradicts the employee's actual answers. Every word in the output was written and reviewed before runtime.

---

## Guardrail 4: Rule-Based Signal Accumulation

The state machine tracks axis signals using simple integer counters. There is no sentiment analysis, no embedding similarity, no "does this response feel like internal locus?" inference.

```python
# Runtime signal recording — all that happens
if selected_option.signal:
    axis, pole = selected_option.signal.split(":")
    state[axis][pole] += 1
```

An integer is incremented. That's it. The system cannot be confused by an ambiguous answer because the signal mapping was resolved at design time, not runtime.

**Hallucination vector closed:** Axis scoring is a counting operation, not a judgment. The same selections always produce the same tally, always produce the same dominant, always produce the same reflection.

---

## Guardrail 5: Deterministic Summary Lookup Table

The final summary is not generated — it is looked up. There are 12 possible combinations of three axes × three possible dominants each (victor/developing/victim, contribution/balanced/entitlement, others/developing/self). Each combination maps to exactly one pre-written paragraph.

```python
key = f"{state['axis1']['dominant']}+{state['axis2']['dominant']}+{state['axis3']['dominant']}"
closing = tree["summary"]["closing_reflections"][key]
```

This is a dictionary lookup. The 12 paragraphs were written by a human, reviewed for tone, and stored in the JSON. The agent cannot produce a 13th paragraph.

**Hallucination vector closed:** No combination of answers can produce an undefined or unexpected summary. The output space is finite and enumerated.

---

## Summary of Closed Hallucination Vectors

| Failure Mode | How LLMs Fail Here | How This System Prevents It |
|---|---|---|
| Inconsistent output | Same input, different responses across sessions | Signal tallies + lookup tables = identical output for identical input |
| Misclassification | LLM misreads tone or intent of a typed response | No free text; options have hardcoded signal mappings |
| Fabricated encouragement | LLM invents supportive content not grounded in answers | All reflection text is pre-written; interpolation only fills named slots |
| Wrong reflection for profile | LLM selects "wrong" empathy frame based on priors | Reflection selection is a conditional branch, not a judgment |
| Drift over time | LLM behavior changes with model updates | Static JSON data file; behavior is determined by data, not model weights |
| Tone inconsistency | LLM varies emotional register unpredictably | All text is authored; the only dynamic element is one interpolated word |

---

## What the LLM Was Used For (During Design)

The LLM was used as:
- A **research collaborator** — summarizing Rotter, Dweck, Campbell, Organ, Maslow, Batson
- A **question critic** — asked to roleplay as different employee personas and identify which options felt leading or fake
- A **structural reviewer** — asked to identify gaps in the branching logic
- A **writing partner** — drafting and refining reflection text for tone (non-moralizing, non-therapist, non-poster)

The LLM was **not** used at runtime. Its output was reviewed, edited, and encoded into static data before any employee would ever see it. The intelligence is in the structure — not in a model running on the server.