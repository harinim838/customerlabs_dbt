# dashboard.py
import streamlit as st
from google.cloud import bigquery
import pandas as pd

# ---- CONFIG ----
PROJECT_ID = "customerlabs-demo"
DATASET = "customerlabs_demo"
LOCATION = "US"

# Initialize BigQuery client
client = bigquery.Client(project=PROJECT_ID, location=LOCATION)

# ---- TABLES ----
tables = {
    "Events Stream": "events_stream",
    "First Click Mart": "mart_first_click",
    "Last Click Mart": "mart_last_click"
}

st.title("📊 Real-time Attribution Dashboard")

# ---- CACHE FUNCTION ----
@st.cache_data(ttl=60)  # cache each table for 60 seconds
def fetch_table(table_name):
    query = f"""
    SELECT *
    FROM `{PROJECT_ID}.{DATASET}.{table_name}`
    LIMIT 100
    """
    return client.query(query).to_dataframe()

# ---- DISPLAY TABLES ----
for display_name, table_name in tables.items():
    st.subheader(f"📁 {display_name}")

    try:
        # Fetch table (cached)
        df = fetch_table(table_name)

        if df.empty:
            st.info("No records found yet.")
        else:
            st.dataframe(df)

        # ---- Safe conversion for charts ----
        if "event_date" in df.columns:
            df["event_date"] = pd.to_datetime(df["event_date"], errors='coerce')

        datetime_cols = df.select_dtypes(include=["datetime64[ns]"]).columns
        numeric_cols = df.select_dtypes(include=["number"]).columns

        # Chart logic
        if len(datetime_cols) > 0 and len(numeric_cols) > 0:
            time_col = datetime_cols[0]
            num_col = numeric_cols[0]
            st.caption(f"Chart: {num_col} over time ({time_col})")
            st.line_chart(df.set_index(time_col)[num_col])
        elif len(numeric_cols) > 0:
            num_col = numeric_cols[0]
            st.caption(f"Chart: {num_col} values")
            st.bar_chart(df[num_col])
        else:
            st.caption("Table displayed; no numeric/time columns available for chart.")

    except Exception as e:
        st.error(f"⚠️ Error loading table `{table_name}`: {e}")

# ---- FOOTER ----
st.markdown("---")
st.markdown("✅ Data fetched live from BigQuery — Streamlit Dashboard .")
