api_key = 'sk-proj-{YOUR_KEY}' #os.getenv("OPENAI_API_KEY")

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from datetime import datetime, timedelta, date
import yfinance as yf
import mysql.connector
import schedule
import time
import threading
import os
from openai import OpenAI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # frontend dev server
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# MySQL setup
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="rootpass",
    database="myapp"
)
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS market_summaries (
    date DATE PRIMARY KEY,
    sp500_change FLOAT,
    nasdaq_change FLOAT,
    dow_change FLOAT,
    sp500_open FLOAT,
    sp500_close FLOAT,
    nasdaq_open FLOAT,
    nasdaq_close FLOAT,
    dow_open FLOAT,
    dow_close FLOAT,
    gpt_summary TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
''')
conn.commit()

# Response model
class MarketSummary(BaseModel):
    date: str
    sp500_change: float
    nasdaq_change: float
    dow_change: float
    sp500_open: float
    sp500_close: float
    nasdaq_open: float
    nasdaq_close: float
    dow_open: float
    dow_close: float
    gpt_summary: str

client = OpenAI(api_key=api_key)

# Generate GPT summary
def generate_gpt_summary(date) -> str:
    prompt = f"""Generate a concise stock market summary for {date} related to major market movers, find out what happened on the day and summarize for top 5-10 popular stocks. 
    Include indices movements. If it is a weekend or holiday for trading, do not include price movement, just find out news and what could happen on next trading day. Also include crypto analysis. 
    Do not include any opening line for the answer, 
    give me a perfect news article with all html tags (just the content in a div tag), also it should be a 5-8 min. 
    If possible, generate tables (make sure with border) and references to navigate for quality content.
"""
    try:
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=4000
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        print(e)
        return "Summary generation failed."

# Generate market summary for a date
def generate_market_summary(date_str: str):
    dt = datetime.strptime(date_str, "%Y-%m-%d")
    next_day = dt + timedelta(days=1)

    def get_open_close(ticker):
        try:
            data = yf.download(
                ticker,
                start=dt.strftime('%Y-%m-%d'),
                end=next_day.strftime('%Y-%m-%d'),
                auto_adjust=False,
                progress=False,
            )
            if data.empty or 'Open' not in data.columns or 'Close' not in data.columns:
                return None, None, None
            open_price = float(data['Open'].iloc[0])
            close_price = float(data['Close'].iloc[0])
            if open_price == 0:
                return None, None, None
            pct_change = round(((close_price - open_price) / open_price) * 100, 2)
            return open_price, close_price, pct_change
        except Exception as e:
            print(f"Error downloading data for {ticker}: {e}")
            return None, None, None

    sp500_open, sp500_close, sp500 = get_open_close("^GSPC")
    nasdaq_open, nasdaq_close, nasdaq = get_open_close("^IXIC")
    dow_open, dow_close, dow = get_open_close("^DJI")

    gpt_summary = generate_gpt_summary(date_str)

    # Save whatever data is available (even if everything is None except gpt_summary)
    cursor.execute("""
        INSERT INTO market_summaries (
            date, sp500_change, nasdaq_change, dow_change,
            sp500_open, sp500_close,
            nasdaq_open, nasdaq_close,
            dow_open, dow_close,
            gpt_summary
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        ON DUPLICATE KEY UPDATE
            sp500_change=VALUES(sp500_change),
            nasdaq_change=VALUES(nasdaq_change),
            dow_change=VALUES(dow_change),
            sp500_open=VALUES(sp500_open),
            sp500_close=VALUES(sp500_close),
            nasdaq_open=VALUES(nasdaq_open),
            nasdaq_close=VALUES(nasdaq_close),
            dow_open=VALUES(dow_open),
            dow_close=VALUES(dow_close),
            gpt_summary=VALUES(gpt_summary)
    """, (
        date_str, sp500, nasdaq, dow,
        sp500_open, sp500_close,
        nasdaq_open, nasdaq_close,
        dow_open, dow_close, gpt_summary
    ))
    conn.commit()

    return {
        "date": date_str,
        "sp500_change": sp500,
        "nasdaq_change": nasdaq,
        "dow_change": dow,
        "sp500_open": sp500_open,
        "sp500_close": sp500_close,
        "nasdaq_open": nasdaq_open,
        "nasdaq_close": nasdaq_close,
        "dow_open": dow_open,
        "dow_close": dow_close,
        "gpt_summary": gpt_summary
    }

@app.post("/generate-summary")
def generate_summary_endpoint(date: str):
    return generate_market_summary(date)

@app.get("/summary")
def get_summary(date: str):
    cursor.execute("SELECT * FROM market_summaries WHERE date = %s", (date,))
    row = cursor.fetchone()
    if not row:
        raise HTTPException(status_code=404, detail="Summary not found")
    return {
        "date": row[0].strftime('%Y-%m-%d'),
        "sp500_change": row[1],
        "nasdaq_change": row[2],
        "dow_change": row[3],
        "sp500_open": row[4],
        "sp500_close": row[5],
        "nasdaq_open": row[6],
        "nasdaq_close": row[7],
        "dow_open": row[8],
        "dow_close": row[9],
        "gpt_summary": row[10],
        "created_at": row[11].strftime('%Y-%m-%d %H:%M:%S')
    }

# Daily scheduler
schedule.every().day.at("18:00").do(lambda: generate_market_summary(date.today().isoformat()))

def run_scheduler():
    while True:
        schedule.run_pending()
        time.sleep(60)

threading.Thread(target=run_scheduler, daemon=True).start()

# Historical loader endpoint
@app.post("/backfill")
def backfill_summaries(start: str, end: str):
    start_date = datetime.strptime(start, "%Y-%m-%d").date()
    end_date = datetime.strptime(end, "%Y-%m-%d").date()
    d = start_date
    results = []
    while d <= end_date:
        try:
            result = generate_market_summary(d.isoformat())
            results.append(result)
        except HTTPException as e:
            print(f"Skipped {d}: {e.detail}")
            results.append({"date": d.isoformat(), "error": str(e.detail)})
        d += timedelta(days=1)
    return results
