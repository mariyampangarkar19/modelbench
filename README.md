# ModelBench: The Hinglish Tax

A research study on how much factual accuracy language models lose when people type Hindi the way they usually do, mixed with English in Roman letters, and what it costs to win it back. ModelBench is not an app: its output is a reproducible experiment harness, the raw results, and a written report.

> **Status:** planning (Dec 2026). No experiments have been run yet. This README is the research plan.

## Research question

When a question is asked in Hinglish instead of Devanagari Hindi or English, **how much accuracy is lost, where inside the model is it lost, and what is the cheapest way to recover it?**

## Prior work and the gap

| Study | What it found |
|---|---|
| [Dwivedi, DAI workshop at AAAI-27](https://github.com/OmuNaman/hindi-urdu-script-facts) | On 461 multiple-choice facts, accuracy drops sharply from Devanagari to Roman-letter Hindi. Copying the model's internal state from the Devanagari run recovers part of it. |
| [Choudhary et al., Findings of EACL 2026](https://aclanthology.org/2026.findings-eacl.291.pdf) | Base models do not reliably match how native speakers mix Hindi and English verbs. |
| [Arimbur et al., 2026](https://arxiv.org/pdf/2611.13058) | Measures token cost for Hindi and Hinglish, but not answer quality. |

Candidate gap, **still to be confirmed by a full literature check**: free-written answers (not multiple choice), real code-mixed Hinglish (not only romanized Hindi), and fixes compared by accuracy recovered per extra token.

## Hypotheses (draft)

- **H1:** free-written factual accuracy is lower for Hinglish than for the same question in Devanagari Hindi or English.
- **H2:** code-mixed Hinglish behaves differently from plain romanized Hindi.
- **H3:** transliterating to Devanagari first recovers more accuracy per extra token than translating to English.
- **H4:** copying internal states from the Devanagari run recovers part of the gap on free-written answers too.

## Method

| Element | Design |
|---|---|
| Questions | About 150 facts with known answers, each written in English, Devanagari Hindi, romanized Hindi and Hinglish, and checked by a native Hindi speaker |
| Models | Small open-weight models that run on a free GPU, so their internals can be inspected |
| Fixes compared | None, transliterate to Devanagari, translate to English, activation patching |
| Outcomes | Correct answers, invented content, input and output tokens, latency |
| Statistics | Paired tests on the same question across conditions; bootstrap confidence intervals |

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
- [ ] Reproduce one result from the Hindi and Urdu script study on one small model
- [ ] Pre-registration: question, hypotheses, metrics
- [ ] Question set and pilot run
- [ ] Full runs, fixes and activation patching
- [ ] Analysis and report

Architecture and repository structure: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)

---
Mariyam Pangarkar · [LinkedIn](https://linkedin.com/in/mariyam-pangarkar) · [Portfolio](https://mariyampangarkar19.github.io)
