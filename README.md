# Critical Resource Management System

Prototype developed for the **Informatica Integration for AI/GenAI Hackathon 2025**, showcasing an enterprise resource management pipeline integrating Informatica Intelligent Cloud Services (IICS), Python, Snowflake, LLM-powered analytics, and Power BI.

---

## Overview

The Critical Resource Management System is an enterprise analytics prototype designed to improve visibility into critical resource utilization through automated data integration, AI-assisted analysis, and interactive dashboards.

The complete solution uses **Informatica Intelligent Cloud Services (IICS)** as the orchestration layer. IICS executes the Python data generation scripts, performs ETL processing, loads processed data into Snowflake, triggers post-session AI scripts, and makes the generated insights available for visualization through Power BI.

This repository contains the Python data generation and analytics components of the architecture.

---

## System Architecture

```text
                 Resource Data
                       │
                       ▼
         Python Data Generation Scripts
                       │
                       ▼
    Informatica Intelligent Cloud Services
                       │
      ETL • Mapping • Filtering • Processing
                       │
                       ▼
                  Snowflake
                       │
                       ▼
         Post-Session Python AI Scripts
             ├── Forecasting
             ├── Anomaly Detection
             └── LLM Insight Generation
                       │
                       ▼
          Results Written Back to Snowflake
                       │
                       ▼
                  Power BI
                       │
                       ▼
          Interactive Business Dashboard
```

---

## Key Features

- Automated enterprise data pipeline orchestrated via Informatica IICS
- Synthetic resource dataset generation and daily incremental updates (`Water Tank`, `Fuel`, `Electricity`, `Food Supplies`, `Medical Kits`)
- Resource utilization forecasting, replenishment logging, and anomaly detection
- LLM-generated operational insights written back to Snowflake (`AI_FORECASTS`, `REPLENISHMENT_LOG`, `ANOMALY_LOG`)
- Interactive Power BI dashboards

---

## Technology Stack

- **Programming & Analytics:** Python, Pandas, SQLAlchemy
- **Enterprise Orchestration:** Informatica Intelligent Cloud Services (IICS)
- **Cloud Data Warehouse:** Snowflake (`snowflake-connector-python`)
- **AI Services:** Azure OpenAI via LangChain (`langchain-openai`, `langchain-community`)
- **Visualization:** Power BI

---

## Getting Started

```bash
git clone https://github.com/Akhil-0190/Critical-Resource-Management-System.git
cd Critical-Resource-Management-System

python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt

# 1. Generate or append synthetic resource data locally
python final_data_generation.py
python final_data_updation.py

# 2. Configure credentials before running the Snowflake + Azure OpenAI script
cp .env.example .env
python AI/final_forecasting.py
```

> **Note on Redacted Templates:** Domain-specific SQL context queries and LLM prompt templates inside `AI/final_forecasting.py` are intentionally redacted in this public repository. Configure `FORECAST_SQL_QUERY`, `FORECAST_SYSTEM_PROMPT`, and `FORECAST_USER_PROMPT` in `.env` (or inline) to run live forecasting against Snowflake.

---

## Screenshots

### Dashboard Overview

![Dashboard Overview 1](image1.png)

![Dashboard Overview 2](image2.png)

---

## Repository Scope

This repository contains the Python scripts developed for the data generation and AI analytics layer. The external enterprise components (Informatica IICS taskflows/mappings, Snowflake tables, and Power BI `.pbix` dashboards) are orchestrated outside this repository.

---

## Acknowledgements

Developed collaboratively for the **Informatica Integration for AI/GenAI Hackathon 2025**.

---

## License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.
