# CommunityPulse — Contributor inactivity and community resilience

**ASU · CSE 575 Statistical Machine Learning · Fall 2026 · Team project**

CommunityPulse investigates how online programming communities lose contributors, which activity patterns predict inactivity, and whether particular topics depend too heavily on a small number of answerers. We analyzed four years of activity in r/learnprogramming and compared individual activity models with reply-network models.

**My role:** Mathew Abraham Palliambil — built the interactive research dashboard, aggregate reporting pipeline, dashboard tests, presentation and report assembly.

[Run the dashboard](#run-the-dashboard) · [Research results](docs/evaluation.md) · [Architecture](#system-architecture) · [My contributions](#my-contributions) · [Original team project](https://github.com/BasilTh/CommunityPulse)

![Original CommunityPulse overview with key research findings](assets/1_overview.png)

## Key findings

| Scale | Prediction | Network contribution |
| --- | --- | --- |
| **270,123** distinct contributors | **0.793** held-out test PR-AUC (gradient boosting) | **+0.0002** validation PR-AUC (adding network features) |
| 1.51M cleaned comments; 188,805 cleaned posts | 0.783 validation PR-AUC, vs. 0.703 recency rule | 95% interval −0.0011 to +0.0013; no evidence of meaningful gain |

The central result was a **negative finding**: graph features have predictive signal on their own, but add almost no information once individual activity is known. The team tested why through ablations, feature correlations and error analysis.

Four named topics were more concentrated among their ten most active answerers than comparable random samples in all 15 quarters: databases/SQL, Java/JVM, C#/.NET and C/C++/systems. The threshold was changed after looking at the results, so treat this as exploratory evidence.

## Interactive dashboard

This repository now runs an adapted version of my original Part 5 dashboard using genuine historical team aggregates rather than fabricated data. It does not require Reddit data, a model API, or a training run.

### 1. Overview and study design

The overview combines the headline results, definitions, quarterly split, and a checklist connecting the original project proposal to delivered features.

### 2. Community activity

Explore monthly posts and comments, contributor counts, new contributors, data cleaning, and inactivity by quarter. The dashboard reports aggregate trends, never individual users.

![Monthly activity and trends in the original dashboard](assets/2_data.png)

### 3. Model performance and error analysis

Compare individual activity, network-only and combined models; select metrics; inspect uncertainty, feature-group ablations, calibration, and errors across recency/tenure groups. The portfolio also includes held-out test results from the final report.

![Original dashboard comparing model PR-AUC and reference rules](assets/3_model.png)

### 4. Topic participation and reliance

Explore topic volume, unanswered rates, contributor counts over time, concentration relative to a random-draw null model, and the share of answers from users who later become inactive.

![Original dashboard showing topic participation and reliance](assets/4_topics.png)

The four screenshots above were captured during the November dashboard development, before December's final held-out evaluation. They are original team project visuals, not a new design or current live statistics.

## System architecture

```mermaid
flowchart TD
    A["Reddit posts + comments · 2020–2023"] --> B["Clean, link replies, remove bots and deleted authors"]
    B --> C["Quarterly contributor snapshots · 90-day observation"]
    C --> D["Individual activity · 12 features"]
    C --> E["Reply network · 17 features"]
    C --> F["Topic classification & concentration"]
    D --> G["Logistic regression / gradient boosting"]
    E --> G
    G --> H["Temporal evaluation · validation & held-out test"]
    B --> I["Pipeline counts"]
    subgraph Dash["My contribution — Part 5"]
      I --> J["Monthly aggregate builder + total reconciliation"]
      J --> K["Aggregate JSON reports"]
      H --> K
      F --> K
      K --> L["Four-tab Streamlit + Plotly dashboard"]
      L --> M["Headless regression tests"]
    end
    classDef mine fill:#d8e7df,stroke:#236c58,color:#16392e;
    class J,K,L,M mine;
```

The shared pipeline defined eligibility (at least five replies in the preceding 90 days) and inactivity (no posts or comments in the next 90 days). The model only uses information available before the snapshot. The topic-specific fragility analysis uses the subsequent outcome descriptively, never as a predictor.

**Original team stack:** Python, pandas, PyArrow/Parquet, scikit-learn, NetworkX, Streamlit, Plotly.

[Architecture and study design](docs/architecture.md) · [Detailed evaluation](docs/evaluation.md)

## My contributions

| Area | What I implemented |
| --- | --- |
| Dashboard | A four-tab Streamlit app integrating the research outputs from Parts 1–4 |
| Data integration | JSON report adapters and monthly Parquet-to-JSON activity summarization |
| Data validation | Reconciled aggregate post/comment totals against the upstream pipeline report and excluded author-level fields |
| Visual analytics | Validation comparisons, ablations, confidence intervals, error slices, calibration, topic metrics and participation trends |
| Robustness | Missing and unreadable report handling; optional results sections; source/owner attribution |
| Testing | Four original Streamlit AppTest cases for standard rendering and missing-report states |
| Delivery | Dashboard screenshots, proposal-to-delivery checklist, presentation and report assembly |

My original work is recorded in commit [`3c01f2a`](https://github.com/BasilTh/CommunityPulse/commit/3c01f2a5c483d8ccdfcdf0fc10592f69c1c32910) on the Part 5 dashboard branch. The research pipeline, modeling and topic methods were developed by my teammates (see [credits](docs/architecture.md#team-and-portfolio-scope)); the research findings are team results.

## Run the dashboard

The showcase uses the original app adapted for standalone viewing. **No original Reddit tables, secrets, model API or online data connection is needed after installation.**

```bash
git clone https://github.com/mpalliam/communitypulse-portfolio.git
cd communitypulse-portfolio
python3 -m venv .venv
source .venv/bin/activate     # Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
streamlit run app.py
```

Open http://localhost:8501. The dependency versions are from the original project; the portfolio was tested in the existing Python 3.15 environment.

```bash
python -m unittest discover -s tests -v
```

The original monthly aggregator is also included, for source review or reuse with an authorized local copy of the original tables. It is not needed to run the app. See [data provenance](docs/data-provenance.md).

| Path | Contents |
| --- | --- |
| [app.py](app.py) | Portfolio entry point |
| [dashboard/app.py](dashboard/app.py) | Adapted original interactive dashboard |
| [dashboard/build_activity_summary.py](dashboard/build_activity_summary.py) | Original aggregate builder and reconciliation logic |
| [reports/](reports/) | Selected non-identifying aggregate artifacts and final report test summary |
| [tests/](tests/) | Headless app and data integrity tests |
| [docs/evaluation.md](docs/evaluation.md) | Historical model and topic results with caveats |
| [docs/architecture.md](docs/architecture.md) | Research design, architecture and credits |
| [assets/](assets/) | Original screenshots of all four views |

## Limitations and future work

- Inactivity measures absence from this subreddit for 90 days, not departure from Reddit.
- One subreddit and one historical window limit generalization; test data was used only for high-level comparisons.
- About 9.6% of replies to deleted authors cannot contribute edges to the reply graph.
- Graph features overlap with activity counts; the observed negligible gain is not proof that graphs never help elsewhere.
- The topic classifier's human-checked weighted agreement was 61.7%, and the concentration threshold was selected after seeing results.
- Topic features were constructed but not included in the final inactivity model.
- Future work: independent newer-period testing, additional communities, learned topic models, continuous activity outcomes and a responder recommender.

**Data and privacy:** the original dataset includes usernames and Reddit text, which are intentionally excluded. This showcase includes only aggregate numerical results and my dashboard code. The full study and training pipeline are in the [team repository](https://github.com/BasilTh/CommunityPulse); access may be required.
