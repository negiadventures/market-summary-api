# 📊 Market Summary AI Dashboard

This project is a full-stack application that provides **daily stock market summaries** using real market data and AI-generated content. It consists of:

- 🧠 A **FastAPI backend** that fetches index data, stores it in MySQL, and generates detailed market reports using OpenAI GPT-4o
- 🖥️ A **React frontend** that lets users select a date and view styled market insights in real time

---

## 📷 Screenshots

### 🖼️ Daily Summary UI
![Market Summary UI](./assets/1.png)

![GPT Summary HTML](./assets/2.png)

> You can customize summaries, view index data, and explore AI-driven HTML articles rendered beautifully with Tailwind CSS.

---

## ⚙️ How to Run the Project

### 🔹 1. Backend Setup (FastAPI)

#### 📦 Prerequisites
- Python 3.9+
- MySQL server running
- OpenAI API key

#### 🛠 Installation

```bash
cd backend
pip install fastapi uvicorn openai mysql-connector-python pydantic yfinance schedule
```

Update your `main.py` with your OpenAI API key and MySQL credentials.

#### 🚀 Start Server

```bash
uvicorn main:app --reload
```

The API will be live at: `http://localhost:8000`

---

### 🔹 2. Frontend Setup (React)

#### 📦 Prerequisites
- Node.js + npm installed

#### 🛠 Installation

```bash
cd frontend
npm install
```

#### 🚀 Start React App

```bash
npm run dev
```

The app will run at: `http://localhost:5173`

Make sure the backend CORS settings allow requests from this URL.

---

## 🌐 API Endpoints

- `POST /generate-summary?date=YYYY-MM-DD` → Generate and save summary
- `GET /summary?date=YYYY-MM-DD` → Fetch saved summary
- `POST /backfill?start=YYYY-MM-DD&end=YYYY-MM-DD` → Generate summaries for a date range

---

## 💡 Highlights

- Combines financial data with LLM-generated HTML content
- Runs daily via scheduled task
- Clean, modern UI with dark mode + Tailwind formatting
- Supports backfilling and live browsing of summaries

---

## 📜 License

MIT License © 2025
