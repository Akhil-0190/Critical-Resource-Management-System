# Critical Resource Management System

Prototype developed for the **Informatica Integration for AI/GenAI Hackathon 2025**, demonstrating an enterprise resource management pipeline integrating Informatica Intelligent Cloud Services (IICS), Snowflake, Python analytics, and Power BI.

---

## Overview

The Critical Resource Management System helps organizations monitor critical resources by combining enterprise ETL workflows, cloud data warehousing, machine learning, and business intelligence into a unified analytics pipeline.

The complete solution uses **Informatica Intelligent Cloud Services (IICS)** to orchestrate the workflow, execute ETL processes, trigger AI analytics, and prepare data for visualization.

This repository primarily contains the Python analytics components developed as part of the overall solution.

---

## Problem Statement

Organizations often manage critical resources across fragmented systems, making it difficult to:

- Monitor resource utilization efficiently
- Forecast future demand
- Detect operational anomalies
- Generate timely business insights
- Support data-driven resource planning

This project demonstrates how enterprise data integration and AI can be combined to improve operational visibility and decision-making.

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
             └── AI Insight Generation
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

## Repository Scope

This repository contains the Python components developed for the project.

The complete solution also included:

- Informatica Intelligent Cloud Services (IICS) workflows
- Snowflake cloud data warehouse
- Power BI dashboards

These enterprise components are not fully represented within this repository.

---

## My Contributions

This project was developed collaboratively by a three-member team.

My primary contributions included:

- Designing the overall analytics workflow.
- Developing the Python data generation pipeline.
- Building AI scripts for forecasting and anomaly detection.
- Integrating Python analytics with the Snowflake data workflow.
- Contributing to the end-to-end system architecture.

Power BI dashboard development was completed by another team member.

---

## Key Features

- AI-based resource demand forecasting
- Anomaly detection for operational monitoring
- Automated enterprise analytics pipeline
- Resource utilization insights
- Interactive Power BI dashboards
- Enterprise ETL workflow using Informatica IICS

---

## Technology Stack

**Programming**
- Python

**Data Integration**
- Informatica Intelligent Cloud Services (IICS)

**Cloud Data Warehouse**
- Snowflake

**Machine Learning**
- Scikit-learn

**Visualization**
- Power BI

**AI**
- OpenAI API

---

## Screenshots

### Dashboard Overview

![](https://github.com/Akhil-0190/critical-resource-management/blob/main/image1.png)

### Analytics Dashboard

![](https://github.com/Akhil-0190/critical-resource-management/blob/main/image2.png)

---

## Future Improvements

- Support real-time streaming pipelines.
- Improve forecasting models with additional historical data.
- Deploy the analytics pipeline using containers.
- Add authentication and role-based access control.
- Expand dashboard capabilities with additional operational metrics.
