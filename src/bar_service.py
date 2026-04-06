from collections import defaultdict
from database import get_connection

minute_buffer = defaultdict(list)
last_minute_data={}

def process_tick(ticker,timestamp,price):
    current_minute= timestamp.replace(second=0, microsecond=0)
    key=(ticker, current_minute)
    if ticker in last_minute_data:
        prev_minute= last_minute_data[ticker]
        if current_minute != prev_minute:
            prev_key = (ticker, prev_minute)

            if prev_key in minute_buffer:
                prices = minute_buffer[prev_key]
                first = prices[0]
                last = prices[-1]
                high = max(prices)
                low = min(prices)
                insert_bar(ticker, prev_minute, first, high, low, last)
                del minute_buffer[prev_key]

    # store current tick
    minute_buffer[key].append(price)
    last_minute_data[ticker] = current_minute

def insert_bar(ticker, timestamp, first, high, low, last):
    conn= get_connection()
    cursor= conn.cursor()
    cursor.execute("""
        INSERT INTO OneMinBars (Ticker, Timestamp, First, High, Low, Last)
        VALUES (?, ?, ?, ?, ?, ?)
    """, ticker, timestamp, first, high, low, last)

    conn.commit()
    conn.close()