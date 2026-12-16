# Evaluation and findings — original team project

The values below are reported by the CommunityPulse final course report (December 2026). The archived machine-readable reports include the November validation analysis. The final test values were transcribed from Tables 2 and 3 into a separate JSON file; they were not rerun in this portfolio.

## Dataset

- 2020–2023: 1,674,889 comments and 238,644 posts before contributor filtering.
- 1,507,632 cleaned contributor comments and 188,805 cleaned contributor posts.
- 1,347,672 linked reply-edge rows; 270,123 distinct contributors.
- 52,154 labeled helper-snapshots; 44.6% inactive overall.
- Topic analysis uses a separate question definition, giving 221,796 questions and 700,601 direct answers.

## Individual activity baseline

Validation (12,797 rows, 44.5% inactive):

| Model | PR-AUC | ROC-AUC | F1 | Precision | Recall |
| --- | ---: | ---: | ---: | ---: | ---: |
| Everyone inactive | 0.445 | 0.500 | 0.616 | 0.445 | 1.000 |
| Fewer replies to others | 0.547 | 0.639 | 0.637 | 0.494 | 0.896 |
| Days since last activity | 0.703 | 0.756 | 0.683 | 0.595 | 0.802 |
| Logistic regression | 0.776 | 0.814 | 0.720 | 0.667 | 0.783 |
| Gradient boosting | 0.783 | 0.821 | 0.728 | 0.656 | 0.817 |

Held-out test (10,010 rows, 45.5% inactive; settings/thresholds fixed on validation):

| Model | PR-AUC | ROC-AUC | F1 | Precision | Recall |
| --- | ---: | ---: | ---: | ---: | ---: |
| Logistic regression | 0.786 | 0.815 | 0.717 | 0.689 | 0.748 |
| Gradient boosting | 0.793 | 0.823 | 0.729 | 0.675 | 0.791 |

Recency was the most important feature group for logistic regression: dropping it lowered validation PR-AUC by 0.023 (95% interval 0.019–0.027). Frequency and tenure were next; removing replies-received features had no significant impact. Validation F1 is optimistic because its threshold is tuned there.

## Reply-network features: negative result

| Split | Model | Individual PR-AUC | Network only | Combined | Gain | 95% interval |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| Validation | Logistic | 0.776 | 0.683 | 0.775 | −0.0006 | −0.0020 to +0.0013 |
| Validation | Boosting | 0.783 | 0.702 | 0.783 | +0.0002 | −0.0011 to +0.0013 |
| Test | Logistic | 0.786 | 0.706 | 0.786 | +0.0004 | Not computed |
| Test | Boosting | 0.793 | 0.722 | 0.793 | +0.0002 | −0.0010 to +0.0014 |

PR-AUC is rounded to three decimals; gains are reported separately at four decimals. The network's standalone signal is real in this study, but adding it to individual activity provides no meaningful improvement. Eight of 17 network features correlated strongly (absolute Spearman 0.86–0.95) with individual activity features. The remaining features had weak correlations with inactivity. Ablations and slices similarly found little incremental signal.

Confidence intervals are based on contributor-level bootstrap resampling (200 draws). The results describe this subreddit and time window, not a universal claim about graph-derived features.

## Topic reliance and resilience

For each topic-quarter, the team compared the actual share of direct answers from the ten most active answerers with 200 random draws of the same answer count. A quarter was marked if the share exceeded the null's 95th percentile.

| Topic | Above-null quarters | Mean excess over null |
| --- | ---: | ---: |
| C# / .NET | 15/15 | +9.0 percentage points |
| Java / JVM | 15/15 | +6.2 pp |
| C, C++ / systems | 15/15 | +4.9 pp |
| Databases / SQL | 15/15 | +4.7 pp |
| Careers and learning | 0/15 | −3.4 pp |

Other was also flagged in all 15 quarters, but is a mixed residual category and not interpreted as a named topic. The final cutoff (all quarters vs. the proposed 50%) was chosen after observing the results.

Data science and ML had a 38.5% unanswered rate, compared with 22.0% overall. The team found that 25–43% of direct answers within each topic came from contributors who became inactive over the following 90 days (train/validation descriptive analysis only). In the 53 clearly human-labeled cases, weighted keyword-topic accuracy was 61.7%, κ≈0.65. The 300-question ChatGPT comparison measured agreement, not independent human accuracy (weighted 55.3%, κ≈0.57).

## Reproducibility and limitations

The standalone dashboard reproduces visualization of report aggregates; it does not reproduce training from raw Reddit data. The original project used a leakage-safe temporal split, but the same individual can occur in multiple quarters. The study is limited to a single community, a historical time period, moderate topic-label agreement and missing graph edges from deleted authors. Detailed ablations/error slices were performed on validation; the final test was used for overall comparison only.

The intended next steps were newer held-out datasets, topic-specific predictive features, a continuous activity outcome, additional communities, a learned topic classifier and a responder recommender.
