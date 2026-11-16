# ModelBench: architecture

Status: locked for v1 (Nov 2026). ModelBench is a research harness, so it has no server and no web app. Its principles are those of reproducible research.

## Principles this design follows

1. **Configuration is data.** Every experiment is fully described by a YAML file; code never hard-codes a model or prompt.
2. **Pure functions and a cache.** A model call is a function of (model, prompt, input, seed, parameters). Its response is cached by a hash of those, so reruns are free and exact.
3. **Raw results are immutable.** Runs only append. Analysis reads raw results and never edits them.
4. **Separate running from grading from analysis.** A grader can be fixed and rerun without paying for model calls again.
5. **One command reproduces everything.** `make reproduce` rebuilds every table and figure from committed raw results.
6. **Ports and adapters.** Models and systems under test sit behind small interfaces.

## Technology decisions

| Layer | Choice | Why |
|---|---|---|
| Language | Python 3.12 | Statistics and ML ecosystem |
| Config | YAML validated by Pydantic | Typed, diffable experiment definitions |
| Runner | asyncio with per-provider rate limits and retries | Many independent calls |
| Cache and results | DuckDB file for querying, Parquet files committed for raw results | No server; results travel with the repo |
| Statistics | NumPy, SciPy, statsmodels | Bootstrap intervals, McNemar and permutation tests |
| Analysis | Jupyter notebooks executed in CI (papermill) | Figures always match the data |
| Report | Markdown with generated figures (Quarto optional) | Built from analysis outputs |
| System under test | QueryPilot's pipeline imported as a library | Stages toggled by config |

## Flow

```mermaid
flowchart LR
    C[experiments/*.yaml] --> G[Grid expander]
    G --> R[Runner] --> CA[(Response cache)]
    R --> RAW[(raw results, Parquet)]
    RAW --> GR[Graders] --> SC[(scores, Parquet)]
    SC --> AN[Analysis notebooks] --> F[figures/, tables/] --> REP[report/]
```

## Repository structure

```
modelbench/
  modelbench/
    config.py         # Pydantic models for experiments
    grid.py           # expands factors into run cells
    runner.py         # async execution, retries, rate limits
    cache.py          # content-addressed response cache
    systems/          # SystemUnderTest port + querypilot.py + direct_llm.py
    models/           # ModelClient port + provider adapters
    graders/          # execution_match.py, llm_judge.py, taxonomy.py
    stats/            # bootstrap.py, paired.py
    store.py          # Parquet and DuckDB access
  experiments/        # one YAML per experiment, plus PREREGISTRATION.md
  datasets/           # questions, gold SQL, gold results, schema-size tags
  results/
    raw/              # committed, append-only
    scores/
  analysis/           # notebooks
  report/
  exercises/          # fundamentals work: sampling, intervals, paired tests
  tests/
  Makefile
```

## Data plan

No database server. Three Parquet tables, queried with DuckDB:

```sql
-- results/raw/runs.parquet (append-only)
run_id          text      -- hash of the full cell config
experiment      text
model           text      -- exact version string
factors         json      -- retrieval, validator, repair_rounds, prompt_style, temperature
question_id     text
seed            integer
output          json      -- final SQL, attempts, refusal flag
input_tokens    integer
output_tokens   integer
cost_usd        double
latency_ms      integer
started_at      timestamp
code_commit     text      -- git SHA of harness and system under test

-- results/scores/scores.parquet (regenerable)
run_id, question_id, seed, grader, grader_version, correct boolean, failure_type text, detail json

-- datasets/questions.parquet
question_id, question, gold_sql, schema_id, schema_size, difficulty
```

The cache is a separate DuckDB file keyed by `sha256(model, prompt, input, seed, params)` and is not committed.

## Key decisions

- **Execution match over string match.** Two different queries can both be right; compare result sets.
- **LLM-as-judge only where needed, and calibrated.** Used for explanation quality, checked against 50 hand labels before its scores count.
- **Pre-register before the full run.** The question, hypotheses and metrics are committed first, so the analysis cannot drift toward whatever looks good.
