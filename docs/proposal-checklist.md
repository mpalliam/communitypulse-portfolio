> Archived checklist from the November 23 dashboard commit. Final test results were subsequently reported in December; see [evaluation](evaluation.md).

# What the proposal promised, and where it is shown

From `docs/project_proposal.pdf`. Status as of Nov 22, 2026 (Part 3 added the same day). The dashboard's Overview tab shows the same list and updates its status from the files present.

| # | Promise in the proposal | Dashboard tab | Source | Status |
|---|---|---|---|---|
| 1 | One programming subreddit; posts, comments, timestamps and reply structure prepared | Data and activity | `pipeline_report.json` | Shown |
| 2 | Bots and entries without authors excluded | Data and activity (funnel) | `pipeline_report.json` | Shown |
| 3 | "Active contributor" and "future inactivity" defined | Overview (definitions) | `docs/decisions.md` | Shown |
| 4 | Individual features: frequency, recency, change, replies received, interaction partners | Model results (feature groups) | `part2_baseline.json` | Shown |
| 5 | Topic participation as a feature | | `data/features/topic_features.parquet` (Part 4) | Built by Part 4, not yet in a model |
| 6 | Baseline model on individual activity only | Model results | `part2_baseline.json` | Shown (validation) |
| 7 | Reply graph; network features (interaction frequency, network characteristics, change in connections' activity) | Model results (reply network) | `part3_combined.json` | Shown: 17 features in 4 groups |
| 8 | Individual-only against individual + interaction comparison | Model results | `part3_combined.json` | Shown (validation): 0.783 vs 0.783 |
| 9 | Evaluation on later periods; features only from before the prediction time | Overview (split by time) | `pipeline_report.json` | Splits shown; test held out |
| 10 | Precision, recall, F1, PR-AUC | Model results | `part2_baseline.json` | Shown (validation) |
| 11 | False positives and false negatives analysed | Model results (where the model gets it wrong) | `part2_baseline.json` | Shown |
| 12 | New users against long-time contributors | Model results (compare groups by tenure) | `part2_baseline.json` | Shown |
| 13 | Ablations: which features help most | Model results (which features matter) | `part2_baseline.json`, `part3_combined.json` | Shown for Parts 2 and 3 |
| 14 | Whether network features really improve prediction | Model results | `part3_combined.json` | Shown: no improvement; gain +0.0002, interval −0.0011 to +0.0013; features redundant with activity counts |
| 15 | Topics from keywords and post flair | Topics | `part4_topics.json` | Shown |
| 16 | Topic labels validated by hand on a sample | Topics (how accurate) | `part4_topics.json` | Shown: 60 by hand, 300 by ChatGPT |
| 17 | Per topic: questions, unique contributors, share of answers by the most active | Topics (summary table, charts) | `part4_topics.json` | Shown |
| 18 | Distinct contributors per topic over time | Topics (answerers over time) | `part4_topics.json` | Shown |
| 19 | Which topics rely on a small number of contributors | Topics | `part4_topics.json` | Shown |
| 20 | Interactive dashboard: aggregate activity, modelling results, topic involvement | All tabs | | Built |
| 21 | Optional: responder recommendation against a comment-count baseline (top five) | Overview (scope note) | | Not attempted; optional, listed as future work |
