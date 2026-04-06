import yliveticker
import logging
from tick_service import insert_tick
from bar_service import process_tick
from datetime import datetime,timezone

# Configure logging
logging.basicConfig(level=logging.INFO)

# This function is called on each ticker update
def on_new_msg(ws,msg):
    try:
        symbol= msg.get("id")
        price= msg.get("price")
        volume= msg.get("dayVolume")
        timestamp= datetime.fromtimestamp(msg.get("timestamp")/1000,tz=timezone.utc)
        exchange= msg.get("exchange")

        insert_tick(symbol, price, volume, timestamp, exchange)
        process_tick(symbol, timestamp, price)

        logging.info(msg)
    except Exception as e:
        logging.error(f"Error processing message: {e}")

# Subscribe to a list of tickers to get real-time updates 
yliveticker.YLiveTicker(
    on_ticker=on_new_msg,
    ticker_names=[
        "CPALL.BK", "PTT.BK", "THB=X", "BTC=X", "^GSPC", "ES=F", "CL=F", "GC=F", "SI=F"
    ]
)