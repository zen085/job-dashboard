import sqlite3
import pandas as pd
import plotly.express as px

DB_NAME = "jobs.db"

def load_data():
    conn = sqlite3.connect(DB_NAME)
    df = pd.read_sql_query("SELECT * FROM Jobs", conn)
    conn.close()
    return df

def company_pie_chart(df):
    data = df["company"].value_counts().head(10).reset_index()
    data.columns = ["company", "count"]

    fig = px.pie(
        data,
        names="company",
        values="count",
        title="Top Hiring Companies (Distribution)"
    )
    return fig

def top_companies_bar(df):
    data = df["company"].value_counts().head(10).reset_index()
    data.columns = ["company", "count"]

    fig = px.bar(
        data,
        x="company",
        y="count",
        title="Top 10 Hiring Companies",
        text="count"
    )
    return fig

def job_trend_line(df):
    if "date_posted" not in df.columns:
        return None

    df["date_posted"] = pd.to_datetime(df["date_posted"], errors="coerce")

    trend = df.groupby(df["date_posted"].dt.date).size().reset_index()
    trend.columns = ["date", "jobs"]

    fig = px.line(
        trend,
        x="date",
        y="jobs",
        title="Job Posting Trends Over Time"
    )
    return fig