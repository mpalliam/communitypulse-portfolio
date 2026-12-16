# Architecture and research design

## Problem

Predict whether an eligible contributor to r/learnprogramming becomes inactive in the 90 days after a quarterly snapshot. Eligibility: at least five replies to other users in the preceding 90 days. Outcome: no comment or post in the subsequent 90 days. A contributor can appear across multiple snapshots; the 52,154 rows represent 32,672 distinct eligible contributors.

## Leakage-safe temporal split

| Split | Quarterly snapshots | Helper-snapshot rows | Inactive |
| --- | --- | ---: | ---: |
| Train | Apr 2020–Apr 2022 | 29,347 | 44.3% |
| Validation | Jul 2022–Jan 2023 | 12,797 | 44.5% |
| Test | Apr 2023–Oct 2023 | 10,010 | 45.5% |

Features only use information before the snapshot; model settings and thresholds are chosen on validation. The held-out evaluation was run once. Earlier history supplies first-seen time only.

## Team pipeline

1. Parse the Pushshift archive for 2020–2023, retaining activity records even where text was removed.
2. Link replies to parents before excluding removed authors and bots. The data release recorded counts and value checksums for seven tables.
3. Generate quarterly helper-snapshot labels.
4. Build twelve individual activity features (frequency, recency, change, replies received and tenure).
5. Build 17 directed, weighted reply-network features (interaction, graph position, partner activity, network change) over pre-snapshot windows.
6. Train logistic regression and gradient boosting for each feature set, with common temporal splits and comparable tuning.
7. Separately classify questions into 11 named topics plus Other, and compare top-10 answer shares to randomized samples of similar size.

## Dashboard design

The Part 5 interface is a report-driven visualization layer. Each upstream part exports structured JSON rather than raw events or predictions. My activity builder merges monthly contributor rows with first-seen months, groups to six aggregate metrics and checks the total posts and comments against upstream counts. The dashboard loads optional reports, caches parsed values by modification time, renders Plotly charts and labels chart sources.

| View | Report inputs |
| --- | --- |
| Overview | Pipeline and aggregate model/topic summaries |
| Data and activity | Pipeline report and monthly activity |
| Model results | Baseline and combined reports; final report test summary added in this portfolio |
| Topics | Topic analysis summary |

Portfolio adaptation: retain the historical dashboard and report formats; add the final report's test table, distinguish its source from archived JSON validation scores, and remove unused checksums/development descriptions from public-safe reports. The portfolio contains no user-level tables, identifiers, source text, or confidential data release.

## Team and portfolio scope

| Person | Role in the final report |
| --- | --- |
| Basil Shibu Thomas | Part 1: data pipeline and shared tables |
| Rithik Ganesan | Part 2: individual activity baseline |
| Akshit Jain | Part 3: reply-network features |
| Soham Rajesh Choulwar | Part 4: topics |
| Mathew Abraham Palliambil | Part 5: results dashboard, presentation and report assembly |

Original work is credited to each teammate. The dashboard source is adapted from Mathew's November 23 commit; the full model training code is intentionally not mirrored. This portfolio does not claim that Mathew authored all research methods or that dashboard reproduction retrains the study.

[Original team repository](https://github.com/BasilTh/CommunityPulse)
