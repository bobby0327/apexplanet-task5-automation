import pandas as pd
from datetime import datetime

def run_pipeline():
    print(f"[{datetime.now()}] Starting Automated ETL Pipeline...")
    df = pd.read_csv("data/cleaned_dataset.csv")
    
    summary = df.groupby("Region").agg({
        "Sales_Amount": "sum",
        "Quantity": "sum",
        "Churn": "mean"
    }).reset_index()
    
    summary.to_csv("data/automated_kpi_report.csv", index=False)
    print(f"[{datetime.now()}] Pipeline finished. Output saved to data/automated_kpi_report.csv")

if __name__ == "__main__":
    run_pipeline()
