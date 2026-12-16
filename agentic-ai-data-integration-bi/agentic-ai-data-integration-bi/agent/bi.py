"""BI metrics and HTML report."""
from html import escape

METRICS = {
    "total": ("Total revenue",
              "SELECT COUNT(*) AS orders, ROUND(SUM(amount),2) AS revenue FROM integrated"),
    "region": ("Revenue by region",
               "SELECT region, ROUND(SUM(amount),2) AS revenue FROM integrated GROUP BY region ORDER BY revenue DESC"),
    "product": ("Revenue by product",
                "SELECT product, ROUND(SUM(amount),2) AS revenue FROM integrated GROUP BY product ORDER BY revenue DESC"),
    "month": ("Monthly trend",
              "SELECT substr(order_date,1,7) AS month, ROUND(SUM(amount),2) AS revenue FROM integrated GROUP BY month ORDER BY month"),
    "customer": ("Top customers",
                 "SELECT customer, ROUND(SUM(amount),2) AS revenue FROM integrated GROUP BY customer ORDER BY revenue DESC LIMIT 3"),
}


def run_metric(db, key):
    title, sql = METRICS[key]
    cur = db.execute(sql)
    return title, [c[0] for c in cur.description], cur.fetchall()


def to_text(title, cols, rows):
    lines = [title, " | ".join(cols)]
    lines += [" | ".join(str(v) for v in r) for r in rows]
    return "\n".join(lines)


def to_html(results, issues):
    def table(cols, rows):
        head = "".join(f"<th>{escape(str(c))}</th>" for c in cols)
        body = "".join("<tr>" + "".join(f"<td>{escape(str(v))}</td>" for v in r) + "</tr>" for r in rows)
        return f"<table><tr>{head}</tr>{body}</table>"

    parts = ["<!doctype html><meta charset='utf-8'><title>BI Report</title>",
             "<style>body{font-family:sans-serif;margin:2em}table{border-collapse:collapse}"
             "td,th{border:1px solid #999;padding:6px 12px}</style><h1>BI Report</h1>"]
    for title, cols, rows in results:
        parts.append(f"<h2>{escape(title)}</h2>{table(cols, rows)}")
    parts.append("<h2>Data quality issues</h2>" + table(["order_id", "issue"], issues))
    return "".join(parts)
