# Ecommerce Data Pipeline (Olist Dataset)

## Overview

This project implements a simple batch data pipeline using a Medallion Architecture (Bronze, Silver, Gold) on the Brazilian E-commerce dataset.

The goal is to transform raw transactional data into business-ready metrics such as revenue, number of orders, and customer activity.

---

## Architecture

The pipeline follows a layered approach:

- **Bronze**: Raw ingestion of CSV files
- **Silver**: Data cleaning (null handling, type casting, deduplication)
- **Gold**: Aggregated business metrics

---

## Datasets Used

To keep the solution simple and focused, only three datasets were selected:

- Orders
- Payments
- Customers

These allow building a meaningful analytical model without unnecessary complexity.

---

## Pipeline Steps

1. Load raw data into Bronze tables
2. Clean and transform data into Silver layer
3. Join datasets and calculate business metrics in Gold layer

---

## Data Quality

Basic data quality checks were applied:

- Removal of null values in key fields
- Deduplication of records
- Safe calculations to avoid division errors

---

## Key Metrics

The Gold layer provides daily metrics:

- **Total Orders**
- **Total Customers**
- **Revenue**
- **Average Order Value (AOV)**

---

## Tech Stack

- Python
- DuckDB
- SQL

---

## How to Run

```bash
pip install -r requirements.txt
python pipeline.py