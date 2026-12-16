# Data provenance and portfolio privacy

The dashboard can be reproduced from five anonymous, aggregate reports plus a final test summary. The original project maintained contributor-level Parquet data privately. No Reddit usernames, post/comment content, IDs, author histories, labels per individual, raw predictions, or private data-download references are included.

| Artifact | Origin |
| --- | --- |
| pipeline_report.json | Original Part 1 row counts, cleaning and split statistics; unused input/table hashes removed |
| activity_monthly.json | Original Part 5 aggregate builder output |
| part2_baseline.json | Original Part 2 aggregate validation results and analysis |
| part3_combined.json | Original Part 3 aggregate validation results and analysis |
| part4_topics.json | Original Part 4 aggregate topic results; development descriptions removed |
| final_test_summary.json | Final December report Tables 2 and 3, transcribed for this portfolio |

The November reports intentionally retain null test fields as archived. The separately identified December summary supplies final held-out values without inventing unreported metrics.

The original monthly builder reads the authorized project data files (not bundled) and creates only aggregate JSON. If the owner has those files in a local authorized environment, run:

```bash
python dashboard/build_activity_summary.py
```

This is optional, and a missing input dataset is expected in the public showcase. The included activity counts are reconciled against the original pipeline totals by the automated integrity checks.

The dashboard source and screenshots are from Mathew's original contribution. Aggregate reports and benchmark results are credited to the team; the original research code and data access remain in the team repository.
