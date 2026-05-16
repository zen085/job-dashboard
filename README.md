# Web Scraper + Live Dashboard

A real-time data collection and visualization system built with Python, APIs, databases, and Streamlit.

This project fetches data from an API endpoint, stores it in a database, and displays the information through a live interactive dashboard.

---

# Project Overview

The application performs three core tasks:

1. Fetches live data from an external API
2. Stores the collected data in a database
3. Displays analytics and visualizations in a Streamlit dashboard

The system runs locally and can be expanded for cloud deployment or automation.

---

# Features

## API Data Collection
- Connects to external API endpoints
- Retrieves live JSON data
- Handles repeated polling and updates
- Cleans and formats incoming data

## Database Storage
- Automatically inserts data into database
- Supports SQLite or PostgreSQL
- Stores timestamps for historical tracking

## Live Dashboard
- Built with Streamlit
- Displays real-time updates
- Interactive charts and tables
- Auto-refresh functionality

---

# Tech Stack

## Backend
- Python
- Requests
- Pandas

## Dashboard
- Streamlit
- Plotly
- Altair

## Database
- SQLite / PostgreSQL

## Server & API Utilities
- Uvicorn
- Starlette

---

# Project Structure

```bash
project/
│
├── Job_Dashboard/
│   ├── __init__.py
│   │
│   ├── api/
│   │   ├── __init__.py
│   │   └── API.py
│   │
│   ├── database/
│   │   ├── __init__.py
│   │   └── db.py
│   │
│   ├── dashboard/
│   │   ├── __init__.py
│   │   └── dashboard.py
│   │
│   ├── utils/
│   │   ├── __init__.py
│   │   └── helpers.py
│
├── requirements.txt
├── .env
├── README.md
└── run.py




## Installation

### 1. Clone the repository

```bash
git clone https://github.com/zen085/job-dashboard.git
```

### 2. Configure Environment Variables

Create a `.env` file in the project root:

```env
API_URL=https://remotive.com/api/remote-jobs
```

---

## Running the Streamlit Dashboard
streamlit run run.py

The dashboard will open locally at:

http://localhost:8501
