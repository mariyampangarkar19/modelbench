# ModelBench: The Hinglish Tax

A research study on how much factual accuracy language models lose when people type Hindi the way they usually do, mixed with English in Roman letters, and what it costs to win it back. ModelBench is not an app: its output is a reproducible experiment harness, the raw results, and a written report.

> **Status:** planning (Dec 2026). No experiments have been run yet. This README is the research plan.

## Research question

Benchmarks of Hinglish usually build their text with translation and romanization scripts. **Does Hinglish typed by a real person cost a model as much accuracy as script-made Hinglish, and how much comes back if it is converted to Devanagari before the model answers?**

## Prior work

Much of the broad question is already answered, so this study stays narrow.

| Study | What it found | What it leaves open |
|---|---|---|
| [CodeMixTax](https://github.com/sthanika-ai/CodeMixTax) | Across 16 models, romanization costs more accuracy than mixing in English words | Uses one scripted romanization, not human typing; suggests transliterating back but does not test it |
| [Dwivedi, DAI workshop at AAAI-27](https://github.com/OmuNaman/hindi-urdu-script-facts) | Accuracy drops from Devanagari to Roman Hindi on multiple-choice facts; common spellings close part of the gap; activation patching recovers part of it | Free-written answers |
| [IndicKLAR](https://arxiv.org/html/2605.29637) | Code-mixed questions in native script stay close to English; translate-then-answer prompting helps | Human-typed Roman input |
| [Hinglish hallucination probing](https://arxiv.org/html/2609.22138) | Models are far less faithful on synthetic Hinglish in free-form answers | Natural, human-written Hinglish |
| [Romanized queries in RAG](https://arxiv.org/html/2612.23682) | Rule-based transliteration did not help retrieval | Direct question answering |

The gap above comes from these papers and a few searches. It is **not yet confirmed** by a full literature check, which is the first task.

## Hypotheses (draft)

- **H1:** human-typed Hinglish and script-romanized Hinglish give different accuracy on the same questions.
- **H2:** converting human-typed Hinglish to Devanagari recovers part of the accuracy lost against Devanagari Hindi.
- **H3:** that conversion recovers more accuracy per extra token than translating to English.

## Method

| Element | Design |
|---|---|
| Questions | About 150 facts with known answers and accepted aliases, each in English, Devanagari Hindi, script-romanized Hinglish and human-typed Hinglish |
| Typists | The author plus a few other Hindi speakers, so the result does not rest on one person's spelling |
| Models | Two or three open-weight models up to about 3B parameters to start; larger ones only if the free GPU allows |
| Conditions | No fix, transliterate to Devanagari, translate to English |
| Grading | Each free-written answer is correct, wrong, or declined. A confident wrong answer counts as invented. The grader is checked against 100 hand labels |
| Statistics | Paired tests on the same question; bootstrap confidence intervals |
| Stretch | Activation patching, only after the behavioural results are in |

## Harness

```mermaid
flowchart LR
    G[Config grid, YAML] --> R[Runner<br/>cached, seeded]
    R --> S[(Results store<br/>one row per run)]
    S --> GR[Graders<br/>answer match, invented content]
    GR --> AN[Analysis notebooks]
    AN --> REP[Report and figures]
```

## Reproducibility

Model versions pinned · prompts and configs committed · seeds and tokens logged · raw results published · one command regenerates every figure

## Plan

- [ ] Literature check: confirm or change the gap
- [ ] Reproduce one result from CodeMixTax or the Hindi and Urdu script study on one small model
- [ ] Pre-registration: question, hypotheses, metrics
- [ ] Question set and pilot run
- [ ] Full runs and fixes
- [ ] Stretch: activation patching
- [ ] Analysis and report

Architecture and repository structure: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)

---
Mariyam Pangarkar · [LinkedIn](https://linkedin.com/in/mariyam-pangarkar) · [Portfolio](https://mariyampangarkar19.github.io)
