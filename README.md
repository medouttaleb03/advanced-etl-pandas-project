# Advanced ETL Pipeline with Pandas

## 📌 Project Overview
This project demonstrates an end-to-end ETL (Extract, Transform, Load) pipeline using **Python & Pandas**.

The pipeline processes raw CSV and JSON data, cleans and enriches it, applies business rules, performs aggregations and rankings, and exports structured datasets ready for analytics or SQL loading.

---

## 🧾 Input Data
- `orders.csv` (CSV): user orders
- `users.json` (JSON): user metadata

---

## 🔄 ETL Steps

### 1. Data Cleaning
- Convert amount to numeric
- Convert date to datetime
- Remove invalid and missing values
- Keep only positive amounts

### 2. Data Enrichment
- Merge orders with users
- Normalize city names
- Create `amount_level` feature

### 3. Time Processing
- Extract year and month
- Filter only 2024 data

### 4. Aggregations
- User-level metrics (total spent, total orders)
- City & category revenue metrics

### 5. Ranking
- Rank users by total spending
- Select top 3 users

### 6. Export
- CSV and JSON outputs

---

## 🛠️ Technologies Used
- Python
- Pandas
- CSV / JSON
- GitHub

---

## 🚀 Output
Processed datasets are exported to the `OUTPUT/` directory in both CSV and JSON formats.

---

## 👤 Author
Mohamed Outtaleb
