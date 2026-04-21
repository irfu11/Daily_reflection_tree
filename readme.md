# Daily Reflection Tree
### DT CultureTech — Knowledge Engineering Assignment Submission

> A fully deterministic end-of-day employee reflection tool.  
> **No LLM at runtime. Same answers → same path. Always.**

---

## Quick Start

### Read the Tree (Part A)
Open `tree/reflection-tree.json`. Every conversation path is traceable by following node IDs. No code required.

### Run the Agent (Part B)

```bash
# Interactive session
python agent/agent.py --tree tree/reflection-tree.json

# Demo — Victor persona (no input required)
python agent/agent.py --tree tree/reflection-tree.json --demo victor

# Demo — Victim persona (no input required)
python agent/agent.py --tree tree/reflection-tree.json --demo victim
```

**Requirements:** Python 3.7+. No pip installs. No API keys.

---

## The Three Axes

| Axis | Spectrum | Psychology |
|------|----------|------------|
| **Locus** | Victim ↔ Victor | Locus of Control (Rotter, 1954) + Growth Mindset (Dweck, 2006) |
| **Orientation** | Entitlement ↔ Contribution | Psychological Entitlement (Campbell et al., 2004) + OCB (Organ, 1988) |
| **Radius** | Self-Centrism ↔ Altrocentrism | Self-Transcendence (Maslow, 1969) + Perspective-Taking (Batson, 2011) |

---

## Node Inventory

| Type | Count | Minimum Required |
|------|-------|-----------------|
| start | 1 | — |
| question | 10 | 8+ ✅ |
| decision | 4 | 4+ ✅ |
| reflection | 9 | 4+ ✅ |
| bridge | 2 | 2+ ✅ |
| summary | 1 | 1+ ✅ |
| end | 2 | 1+ ✅ |
| **Total** | **29** | **25+ ✅** |

---

## Key Design Principles

1. **No free text.** Every question has 4 fixed options. No classification. No inference.
2. **Signal tallying.** Options carry `signal` tags that increment integer counters. Decision nodes compare counts.
3. **Template interpolation only.** Reflection text uses `{placeholder}` slots filled by direct dictionary lookup — not generation.
4. **12 deterministic summary outcomes.** All possible axis-dominant combinations are pre-written and indexed.
5. **No moralizing.** Even the "victim/entitlement/self" path closes with curiosity, not judgment.

---

## Evaluation Criteria Addressed

| Criterion | Where to look |
|-----------|--------------|
| Tree quality & conversation flow | `tree/reflection-tree.json` — read all question and reflection nodes |
| Psychological grounding | `write-up.md` §3–4, `guardrails.md` |
| Data structure (readable, traceable) | `tree/reflection-tree.json` — follow `parentId` chains |
| Write-up clarity | `write-up.md` |
| Visual diagram | `tree/tree-diagram.md` |
| Working agent (bonus) | `agent/agent.py` |
| Sample transcripts (bonus) | `transcripts/persona-transcripts.md` |
| Hallucination guardrails (mandatory) | `guardrails.md` |