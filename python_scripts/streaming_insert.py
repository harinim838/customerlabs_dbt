from google.cloud import bigquery
from datetime import datetime

# Create BigQuery client
client = bigquery.Client()

# Replace with your actual project and dataset
dataset_id = "customerlabs-demo.customerlabs_demo"

# Rows to insert
rows_to_insert = [
    {
        "event_date": datetime.today().strftime("%Y%m%d"),
        "event_name": "purchase",
        "user_pseudo_id": "user_123",
        "source": "google",
        "medium": "cpc",
        "country": "US",
    }
]

# Full table ID
table_id = f"{dataset_id}.events_stream"

# Insert rows
errors = client.insert_rows_json(table_id, rows_to_insert)

if not errors:
    print("Streaming insert success!")
else:
    print("Errors:", errors)
