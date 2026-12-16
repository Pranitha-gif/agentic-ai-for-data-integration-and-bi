"""Data quality rules applied before loading."""


def clean_sales(rows):
    good, issues, seen = [], [], set()
    for row in rows:
        oid = row.get("order_id")
        if oid in seen:
            issues.append((oid, "duplicate order"))
            continue
        seen.add(oid)
        try:
            amount = float(row["amount"])
        except (KeyError, TypeError, ValueError):
            issues.append((oid, "missing or invalid amount"))
            continue
        good.append({**row, "amount": amount})
    return good, issues
