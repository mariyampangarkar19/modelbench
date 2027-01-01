# ModelBench: The Hinglish Tax

A research study on how much factual accuracy language models lose when people type Hindi the way they usually do, mixed with English in Roman letters, and what it costs to win it back. ModelBench is not an app: its output is a reproducible experiment harness, the raw results, and a written report.

> **Status:** planning (Dec 2026). No experiments have been run yet. This README is the research plan.

## Research question

Benchmarks of romanized Hindi and Hinglish mostly build their text with scripts or language models. **For factual questions, does script-made Hinglish predict how models do on Hinglish typed by people, or does it overstate or understate the drop?**

A second question checks an earlier finding in a new setting: how much accuracy comes back if typed Hinglish is converted to Devanagari before the model answers?

## Prior work

This is an extension of existing work, not a new problem.

| Study | What it found | What it leaves for this study |
|---|---|---|
| [Script Gap](https://arxiv.org/html/2512.10780) | On real typed messages in a health triage task, Roman script scores lower than native, and converting back to native script recovers most of it | Factual questions; the same question typed and script-made |
| [CodeMixTax](https://github.com/sthanika-ai/CodeMixTax) | Across 16 models, romanization costs more than mixing in English words | Uses one scripted romanization, not human typing |
| [Dwivedi, DAI workshop at AAAI-27](https://github.com/OmuNaman/hindi-urdu-script-facts) | Accuracy drops in Roman letters on multiple-choice facts; common spellings close part of the gap | Free-written answers; spellings from real typists |
| [IndicKLAR](https://arxiv.org/html/2605.29637) | Code-mixed questions in native script stay close to English | Roman input typed by people |
| [Hinglish hallucination probing](https://arxiv.org/html/2609.22138) | Models are far less faithful on synthetic Hinglish | Natural, human-written Hinglish |

The gap comes from these papers and a few searches. It is **not yet confirmed** by a full literature check, which is the first task.

## Hypotheses (draft)

- **H1:** on the same questions, accuracy on typed Hinglish differs from accuracy on script-made Hinglish.
- **H2:** converting typed Hinglish to Devanagari recovers most of the drop against Devanagari Hindi, as it did for health triage.

## Method

| Element | Design |
|---|---|
| Questions | Facts with known answers, preferably from an openly licensed set. 100 for the pilot; about 300 to 400 for the full study |
| Forms | English, Devanagari Hindi, script-made Hinglish, typed Hinglish |
| Typists | The author and at least three other Hindi speakers. Each typed item records who typed it, as a code |
| Spelling or wording | Typed items are tagged by whether the typist kept the words and only romanized them, or rephrased |
| Models | Chosen by a 30-question check: a model stays only if it answers at least about 40% in Devanagari, otherwise there is no drop to measure |
| Conditions | Direct, converted to Devanagari, translated to English |
| Grading | Correct, wrong, or declined. A confident wrong answer counts as invented. The grader is checked against 100 hand labels |
| Statistics | Paired tests on the same question; bootstrap intervals that resample questions and typists |
| Stretch | Activation patching, only after the behavioural results are in |

**What the sample can detect.** With paired answers and about 15% of questions changing between two forms, 150 questions can reliably detect only a gap of about 9 points, and 400 about 5 or 6. A smaller difference should be reported as inconclusive, not as no difference.

## Harness

```mermaid
flowchart LR
    G[Config grid, YAML] --> R[Runner<br/>resumable, seeded]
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
