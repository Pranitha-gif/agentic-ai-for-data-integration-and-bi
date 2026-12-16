"""The agent: plans steps for a goal, runs tools, and records what it did."""
from pathlib import Path

from . import bi, connectors, quality, warehouse

KEYWORDS = {
    "region": ("region", "area"),
    "product": ("product", "item"),
    "month": ("month", "trend"),
    "customer": ("customer", "client"),
    "total": ("total", "overall"),
}


class DataAgent:
    def __init__(self, data_dir="data"):
        self.data_dir = data_dir
        self.db = None
        self.issues = []
        self.log = []

    def integrate(self):
        sources = connectors.discover(self.data_dir)
        self.log.append(f"discovered sources: {', '.join(sources)}")
        missing = {"sales", "customers"} - set(sources)
        if missing:
            raise ValueError(f"missing sources: {', '.join(sorted(missing))}")
        sales, self.issues = quality.clean_sales(sources["sales"])
        self.log.append(f"quality check: {len(sales)} rows kept, {len(self.issues)} rejected")
        self.db = warehouse.build(sales, sources["customers"])
        self.log.append("integrated sales with customers")

    def plan(self, goal):
        words = goal.lower()
        chosen = [m for m, keys in KEYWORDS.items() if any(k in words for k in keys)]
        if chosen:
            return chosen
        if "report" in words or "summary" in words:
            return list(bi.METRICS)
        return []

    def ask(self, goal):
        if self.db is None:
            self.integrate()
        steps = self.plan(goal)
        self.log.append(f"plan for '{goal}': {steps or 'no matching metric'}")
        return [bi.run_metric(self.db, s) for s in steps]

    def report(self, path="output/report.html"):
        results = self.ask("full report")
        out = Path(path)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(bi.to_html(results, self.issues), encoding="utf-8")
        return out
