# 🚀 Real-Time Financial Market Streaming & Observability Dashboard

A high-frequency real-time financial market analytics platform built using **Grafana**, **MySQL**, and **Python**. This project ingests sub-second market trade ticks, stores them in an indexed relational time-series database, and visualizes real-time metrics on a live operational Grafana dashboard.

---

## 📊 Project Preview

*(Tip: Take a screenshot or record a GIF of your live dashboard moving and place the image here!)*
`![Live Dashboard Preview](screenshots/dashboard_preview.png)`

---

## 🛠️ Architecture & Tech Stack

* **Data Ingestion:** Python (`mysql-connector-python`) continuous streaming loop simulating sub-second market ticks.
* **Database / Storage:** MySQL Workbench (Time-Series schema design with `TIMESTAMP` indexing).
* **Observability & Analytics:** Grafana (Custom Gauges, Time-Series Charts, Stat Cards, and Live Auto-Refresh).
* **Configuration:** Infrastructure as Code (Grafana JSON Model export).

```text
[ Python Live Data Feeder ] ──(1-sec stream)──> [ MySQL Database ] ──(DirectQuery)──> [ Grafana Dashboard ]