# ModelBench: architecture

Status: draft (Dec 2026), for the Hinglish study. ModelBench is a research harness, so it has no server and no web app. Its principles are those of reproducible research.

## Principles this design follows

1. **Configuration is data.** Every experiment is fully described by a YAML file; code never hard-codes a model or prompt.
2. **Reruns skip finished work.** Each row has a `run_id` hashed from model revision, prompt, input, seed and parameters. A rerun computes only missing ids.
3. **Raw results are immutable.** Runs only append. Analysis reads raw results and never edits them.
4. **Separate running from grading from analysis.** A grader can be fixed and rerun without paying for model calls again.
5. **One command reproduces everything.** `make reproduce` rebuilds every table and figure from committed raw results.
6. **Ports and adapters.** Models and fixes sit behind small interfaces.

## Technology decisions

| Layer | Choice | Why |
|---|---|---|
| Language | Python 3.12 | Statistics and ML ecosystem |
| Models | Hugging Face Transformers, small open-weight models | Internals are accessible |
| Interpretability | PyTorch forward hooks for activation patching | Few dependencies, every step visible |
| Compute | Free Colab or Kaggle GPU | Free GPUs are not guaranteed, so runs must resume; 7 to 9B models may need 8-bit loading |
| Config | YAML validated by Pydantic | Typed, diffable experiment definitions |
| Results | One Parquet file per finished batch, queried with DuckDB | No server; a disconnect loses only the batch in progress |
| Transliteration | To be chosen in week 1 (IndicXlit is MIT licensed but installs fairseq from source, so test it first) | The fix must run on the free GPU |
| Statistics | NumPy, SciPy, statsmodels | Bootstrap intervals, McNemar and permutation tests |
| Analysis | Jupyter notebooks | Figures are built from committed results |

## Flow

```mermaid
flowchart LR
    C[experiments/*.yaml] --> G[Grid expander]
    Q[datasets/questions] --> R
    G --> R[Runner] --> RAW[(raw results, Parquet)]
    RAW --> GR[Graders] --> SC[(scores, Parquet)]
    SC --> AN[Analysis notebooks] --> F[figures/, tables/] --> REP[report/]
```

## Repository structure

```
modelbench/
  modelbench/
    config.py         # Pydantic models for experiments
    grid.py           # expands factors into run cells
    runner.py         # batched generation, resumable
    models.py         # load a pinned model and tokenizer
    fixes/            # transliterate.py, translate.py (patching.py is a stretch)
    graders/          # answer_match.py, invented_content.py (correct / wrong / declined)
    stats/            # bootstrap.py, paired.py
    store.py          # Parquet and DuckDB access
    schema.py         # data models (built)
  experiments/        # one YAML per experiment, plus PREREGISTRATION.md
  datasets/           # questions in every language form, gold answers
  results/
    raw/              # committed, append-only
    scores/
  analysis/           # notebooks
  report/
  tests/
  Makefile
```

## Data plan

```sql
-- datasets/questions.parquet
question_id, form (en | hi_deva | hinglish_scripted | hinglish_typed), typist_id, text, gold_answers, topic, checked_by_human

-- results/raw/runs.parquet (append-only)
run_id, experiment, model, question_id, form, fix, seed, output,
input_tokens, output_tokens, extra_tokens_for_fix, latency_ms, started_at, code_commit

-- results/scores/scores.parquet (regenerable)
run_id, grader, grader_version, correct, invented, detail
```

## Key decisions

- **Same fact, several forms.** Every comparison is paired on the question.
- **Human-checked text.** Hindi and Hinglish forms are verified by a native speaker, not taken straight from machine translation.
- **Automatic graders are calibrated.** Checked against hand labels before their scores count.
- **Pre-register before the full run.** The question, hypotheses and metrics are committed first.

See also [user stories](USER_STORIES.md) and [data and security rules](DATA_AND_SECURITY.md).
