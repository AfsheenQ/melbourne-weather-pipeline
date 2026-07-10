import requests
import pandas as pd
from google.cloud import bigquery, client

# Configuration
API_URL = (
    "https://archive-api.open-meteo.com/v1/archive?latitude=-37.8136&longitude=144.9631"
    "&start_date=2016-01-01&end_date=2026-01-01&daily=temperature_2m_max,temperature_2m_min"
    "&timezone=Australia%2FSydney"
)

PROJECT_ID = "jaffle-shop-495613"
DATASET_ID = "melbourne_weather"
TABLE_ID = "raw_daily_weather"

def fetch_weather_data():
    response = requests.get(API_URL)
    data = response.json()

    df = pd.DataFrame({
        'date':data['daily']['time'],
        'temp_max': data['daily']['temperature_2m_max'],
        'temp_min': data['daily']['temperature_2m_min']
    })

    df['date'] = pd.to_datetime(df['date'])
    return df

def load_to_bigquery(df):
    client = bigquery.Client(project=PROJECT_ID)
    table_ref = f"{PROJECT_ID}.{DATASET_ID}.{TABLE_ID}"

    schema = [
        bigquery.SchemaField("date", "DATE"),
        bigquery.SchemaField("temp_max", "FLOAT64"),
        bigquery.SchemaField("temp_min", "FLOAT64"),
    ]

    job_config = bigquery.LoadJobConfig(
        schema = schema,
        write_disposition="WRITE_TRUNCATE"
    )

    df['date'] = df['date'].dt.date

    job = client.load_table_from_dataframe(df, table_ref, job_config = job_config)

    job.result()
    print(f"Loaded {len(df)} rows to {table_ref}")

if __name__ == "__main__":
    print("Fetching weather data..")
    df = fetch_weather_data()
    print(f"Fetched {len(df)} rows")
    print(load_to_bigquery(df))