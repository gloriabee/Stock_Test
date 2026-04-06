from fastapi import FastAPI
from database import get_connection

app = FastAPI()

@app.get("/one_min_bars")
def get_bars(ticker: str, start: str, end: str):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT Ticker, Timestamp, First, High, Low, Last
        FROM OneMinBars
        WHERE Ticker = ?
        AND Timestamp BETWEEN ? AND ?
        ORDER BY Timestamp
    """, ticker, start, end)

    rows= cursor.fetchall()
    result = []
    for row in rows:
        result.append({
            "ticker": row[0],
            "timestamp": row[1],
            "first": row[2],
            "high": row[3],
            "low": row[4],
            "last": row[5]
        })

    return result