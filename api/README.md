# 📈 Market Summary Generator API

This FastAPI-based project provides daily and historical market summaries (S&P 500, Nasdaq, and Dow Jones) enriched with AI-generated reports using OpenAI's GPT model. Summaries include market index changes, stock openings/closings, and relevant financial news wrapped in HTML.

## 🚀 Features

- 🧠 Generates GPT-4o-based market summaries with AI-written HTML news content
- 📊 Tracks daily changes in major indices (S&P 500, Nasdaq, Dow)
- 💾 Stores summaries in a MySQL database
- 📆 Backfills summaries for date ranges
- 🔁 Auto-generates summaries daily at 6 PM using `schedule`

## 🛠 Setup

### Prerequisites

- Python 3.9+
- MySQL Server
- [OpenAI API Key](https://platform.openai.com/account/api-keys)

### Installation

1. Clone this repo:

```bash
git clone https://github.com/negiadventures/market-summary-api.git
cd market-summary-api
```

2. Install dependencies:

```bash
pip install -r req.txt
```

3. Set up `.env` or directly assign your OpenAI key in the script:

```python
api_key = "sk-..."  # Replace with your OpenAI API key
```

4. Ensure MySQL is running and credentials match:

```python
host="localhost",
user="root",
password="rootpass",
database="myapp"
```

---

## ▶️ Running the Backend


Start the FastAPI application using `uvicorn`:

```bash
uvicorn main:app --reload
```

- The backend will be available at: [http://localhost:8000](http://localhost:8000)
- CORS is configured to allow access from your frontend (e.g., `http://localhost:5173`)
- A background scheduler will automatically run daily at 6:00 PM server time to generate summaries

To run in production mode, you might want to use:

```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```

---


## 📬 API Endpoints

### `POST /generate-summary?date=YYYY-MM-DD`

Generates and stores a summary for a given date.


**Example:**

```bash
curl -X POST "http://localhost:8000/generate-summary?date=2024-08-01"
```

---

### `GET /summary?date=YYYY-MM-DD`

Retrieves a previously generated summary for a specific date.

**Example:**

```bash
curl -X POST "http://localhost:8000/summary?date=2024-07-31"
```
---

### `POST /backfill?start=YYYY-MM-DD&end=YYYY-MM-DD`

Backfills summaries for a date range using query parameters.

**Example:**

```bash
curl -X POST "http://localhost:8000/backfill?start=2024-07-01&end=2024-07-31"
```

## 🧠 GPT Prompt

The model generates a financial news article in HTML format covering:

- Major market movers
- Indices changes
- Crypto analysis
- Future trading expectations

## 🗃 MySQL Table: `market_summaries`

| Column         | Type      |
|----------------|-----------|
| date           | DATE      |
| sp500_change   | FLOAT     |
| nasdaq_change  | FLOAT     |
| dow_change     | FLOAT     |
| sp500_open     | FLOAT     |
| sp500_close    | FLOAT     |
| nasdaq_open    | FLOAT     |
| nasdaq_close   | FLOAT     |
| dow_open       | FLOAT     |
| dow_close      | FLOAT     |
| gpt_summary    | TEXT      |
| created_at     | TIMESTAMP |

## 🧾 License

MIT License © 2025

/backfill?start=2021-01-01&end=2021-01-10 to test historical generation.



