from database import get_connection

def insert_tick(ticker, price, volume, timestamp,exchange):
    conn = get_connection()
    cursor = conn.cursor()
    insert_query = """
    INSERT INTO ticks (ticker, price, volume, timestamp, exchange)
    VALUES (?, ?, ?, ?, ?)
    """
    cursor.execute(insert_query, (ticker, price, volume, timestamp, exchange))
    conn.commit()
    conn.close()