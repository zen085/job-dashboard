import sqlite3
import os
import pandas as pd
import streamlit as st
from streamlit_autorefresh import st_autorefresh
import html

from api.API import fetch_jobs
from database.db import insert_jobs
from utils.helpers import (
    company_pie_chart,
    top_companies_bar,
    job_trend_line
)


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
print (BASE_DIR)
DB_PATH = os.path.join(os.path.dirname(BASE_DIR),"database","jobs.db")


def get_connection():
    if not os.path.exists(DB_PATH):
        st.error("❌ Database not found")
        st.stop()

    return sqlite3.connect(DB_PATH, check_same_thread=False)


@st.cache_data(ttl=30)
def load_data():
    conn = get_connection()
    df = pd.read_sql_query("SELECT * FROM jobs", conn)
    conn.close()

    if "date_posted" in df.columns:
        df["date_posted"] = pd.to_datetime(
            df["date_posted"],
            errors="coerce"
        )

    return df


def main():

    # PAGE CONFIG
    st.set_page_config(
        page_title="Remote Jobs",
        layout="wide"
    )

    st_autorefresh(interval=300000, key="refresh")

    # LOAD DATA
    with st.spinner("Loading job listings..."):
        df = load_data()

    # API FETCH
    if st.sidebar.button("🔄 Fetch Jobs from API"):

        with st.spinner("Fetching latest jobs from API..."):

            jobs = fetch_jobs()

            if jobs:
                insert_jobs(jobs)
                st.cache_data.clear()
                st.success(f"✅ {len(jobs)} jobs fetched and stored!")
            else:
                st.warning("⚠️ No jobs returned from API")

        st.rerun()

    # HEADER
    st.title("Remote Jobs Dashboard 💼")
    st.caption("Live job listings")

    # SIDEBAR
    st.sidebar.header("🔎 Filters")

    search = st.sidebar.text_input("Search jobs")

    # COMPANY FILTER
    if "company" in df.columns:
        companies = df["company"].dropna().unique()

        selected_company = st.sidebar.selectbox(
            "Company",
            ["All"] + sorted(list(companies))
        )
    else:
        selected_company = "All"

    # LOCATION FILTER
    if "location" in df.columns:
        locations = df["location"].dropna().unique()

        selected_location = st.sidebar.selectbox(
            "Location",
            ["All"] + sorted(list(locations))
        )
    else:
        selected_location = "All"

    # RECENT JOBS
    if "date_posted" in df.columns:
        recent_jobs = df["date_posted"].notna().sum()
    else:
        recent_jobs = 0

    # FILTER LOGIC
    filtered_df = df.copy(deep=True)

    if search:
        filtered_df = filtered_df[
            filtered_df["title"].str.contains(
                search,
                case=False,
                na=False,
                regex=False
            )
            |
            filtered_df["company"].str.contains(
                search,
                case=False,
                na=False,
                regex=False
            )
        ]

    if selected_company != "All":
        filtered_df = filtered_df[
            filtered_df["company"] == selected_company
        ]

    if selected_location != "All":
        filtered_df = filtered_df[
            filtered_df["location"] == selected_location
        ]

    if filtered_df.empty:
        st.warning("❌ No results found.")

    # METRICS
    metric1, metric2, metric3 = st.columns(3)

    metric1.metric("Total jobs", len(df))

    metric2.metric(
        "Companies",
        df.company.nunique() if "company" in df.columns else 0
    )

    metric3.metric("Recent jobs", recent_jobs)

    # CHARTS
    st.subheader("📊 Analytics Dashboard")

    top_companies_chart, company_pie = st.columns(2)

    with top_companies_chart:
        st.plotly_chart(
            top_companies_bar(df),
            use_container_width=True
        )

    with company_pie:
        st.plotly_chart(
            company_pie_chart(df),
            use_container_width=True
        )

    # TRENDS
    st.subheader("📈 Job Trends")

    trend_fig = job_trend_line(df)

    if trend_fig:
        st.plotly_chart(trend_fig, use_container_width=True)
    else:
        st.info("No date data available for trend analysis.")

    # JOB LISTINGS
    st.subheader("Job Listings")

    for row in filtered_df.itertuples(index=False):

        text_col, button_col = st.columns([4, 1])

        with text_col:
            st.markdown(f"### {html.escape(str(row.title))}")

            st.caption(
                f"{row.company} | "
                f"{getattr(row, 'location', 'Remote')}"
            )

        with button_col:
            if hasattr(row, "url") and pd.notna(row.url):
                st.link_button("Apply", row.url)