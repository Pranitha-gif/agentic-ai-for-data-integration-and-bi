# Agentic AI for Data Integration and BI

A simple base project. An agent discovers data sources (CSV, JSON), checks quality,
integrates them in SQLite, plans which metrics answer a question, and builds an HTML report.

## Run (Python 3.8+, no extra packages)
    python main.py
    python -m unittest discover -s tests -t .

## Structure
    agent/connectors.py  read sources
    agent/quality.py     reject duplicates and bad amounts
    agent/warehouse.py   integrate in SQLite
    agent/bi.py          metrics and HTML report
    agent/core.py        planning agent and activity log
    data/                sample data

## Note
The planner is rule-based (keyword matching), so it runs offline without an API key.
To make it LLM-driven, replace `DataAgent.plan()` with a model call that returns
a list of metric names from `bi.METRICS`.
