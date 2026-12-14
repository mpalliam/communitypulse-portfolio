# CommunityPulse

CommunityPulse was an ASU CSE 575 team project on contributor inactivity and topic participation in online programming communities. The team studied r/learnprogramming activity from 2020–2023 and asked whether reply-network features improved inactivity prediction when added to individual activity features.

**My role — Mathew Abraham Palliambil.** I built the four-tab Streamlit dashboard that brought the team's activity, modeling, and topic results together. I automated monthly post and comment aggregation from Parquet into JSON and checked those totals against the upstream pipeline report. I added four headless dashboard checks covering normal rendering and missing-report states.

## Run the dashboard

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

This standalone recreation uses synthetic aggregates and illustrative model scores. Every chart runs locally without downloading the original dataset. Month, snapshot, and topic filters let you explore the four views:

| View | What it shows |
| --- | --- |
| Overview | Post and comment totals for the selected period |
| Data and activity | Monthly post and comment trends |
| Model results | A comparison of individual activity, reply-network, and combined model scores |
| Topics | Question volume, unanswered rate, and contributor counts |

## Original team work

Basil led the shared data pipeline. Rithik and Akshit worked on the inactivity models, and Soham worked on topic analysis. My dashboard integrated their results for the team presentation. The original contribution is recorded in commit `3c01f2a` on the `part-5-dashboard` branch.

[CommunityPulse team repository](https://github.com/BasilTh/CSE575-CommunityPulse)
