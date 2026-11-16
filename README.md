# ModelBench

An empirical evaluation and benchmarking research project on LLM systems. ModelBench is not an app: its output is a reproducible experiment harness, the raw results, and a written report.

> **Status:** in design (Nov 2026). Fundamentals and experiment design come first; this README is the research plan.

## Research question

The working question is **which pipeline choices make LLM text-to-SQL reliable, and what does each one cost?** It uses [QueryPilot](https://github.com/mariyampangarkar19/querypilot) as its test bed. The question stays open to revision until the pre-registration is written; other candidates are cost against quality across models, RAG effectiveness, and failure modes.

## Hypotheses (draft)

- **H1:** schema retrieval improves accuracy on large schemas more than moving to a larger model does.
- **H2:** one round of error-driven repair recovers most fixable failures; a second adds little.
- **H3:** a smaller model with validation and repair matches a larger model alone, at under half the cost.
- **H4:** instructions planted in data values change generated SQL at a measurable rate.

## Method

| Element | Design |
|---|---|
| Factors | Model tier, schema retrieval, validator, repair rounds, prompt style |
| Data | A hand-written question set plus a slice of a public text-to-SQL benchmark, split by schema size |
| Runs | Several seeds per configuration, at two temperatures |
| Outcomes | Execution accuracy, cost per correct answer, latency, a labelled failure taxonomy |
| Statistics | Bootstrap confidence intervals; paired tests when comparing configurations on the same questions |

## Harness

```mermaid
flowchart LR
    G[Config grid, YAML] --> R[Runner<br/>async, cached, rate-limited]
    R --> S[(Results store<br/>one row per run, question, seed)]
    S --> GR[Graders<br/>execute and compare]
    GR --> AN[Analysis notebooks]
    AN --> REP[Report and figures]
```

## Reproducibility

Model versions and dates pinned · prompts and configs committed · seeds and costs logged · raw results published · one command regenerates every figure

## Plan

- [ ] Statistics and ML fundamentals (sampling, confidence intervals, paired tests, experiment design)
- [ ] Pre-registration: question, hypotheses, metrics
- [ ] Harness and pilot run
- [ ] Full runs
- [ ] Analysis, report and article

Architecture, repository structure and database plan: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)

---
Mariyam Pangarkar · [LinkedIn](https://linkedin.com/in/mariyam-pangarkar) · [Portfolio](https://mariyampangarkar19.github.io)
