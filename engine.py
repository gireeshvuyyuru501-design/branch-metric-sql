import sqlite3


def run(data):
    question = data['question'].lower()
    if 'revenue' in question or 'sales' in question:
        previous, current = 'q1 * price1', 'q2 * price2'
    elif 'orders' in question:
        previous, current = 'q1', 'q2'
    else:
        raise ValueError("Ask about revenue or orders")
    sql = f"SELECT branch, {previous} AS prior, {current} AS latest FROM sales"
    if 'declin' in question or 'fell' in question:
        sql += f" WHERE {current} < {previous}"
    db = sqlite3.connect(':memory:')
    db.execute("CREATE TABLE sales(branch TEXT PRIMARY KEY,q1 INT,price1 REAL,q2 INT,price2 REAL)")
    db.executemany("INSERT INTO sales VALUES (?,?,?,?,?)", data['branches'])
    db.execute("PRAGMA query_only=ON")
    rows = db.execute(sql).fetchall()
    db.close()
    changes = {city: round(new-old, 2) for city, old, new in rows}
    return dict(summary=f"{len(rows)} branches matched", metrics=changes,
                details=dict(sql=sql, columns=['branch','prior','latest'], rows=rows))
