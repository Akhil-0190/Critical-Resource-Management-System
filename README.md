# Critical Resource Management System

Prototype developed for the **Informatica Integration for AI/GenAI Hackathon 2025**, demonstrating an enterprise resource management pipeline integrating Informatica Intelligent Cloud Services (IICS), Python, Snowflake, LLM-powered analytics, and Power BI.

---

## Overview

The Critical Resource Management System is an enterprise analytics prototype designed to improve visibility into critical resource utilization through automated data integration, AI-assisted analysis, and interactive dashboards.

The complete solution uses **Informatica Intelligent Cloud Services (IICS)** as the orchestration layer. IICS executes the Python data generation scripts, performs ETL processing, loads processed data into Snowflake, triggers post-session AI scripts, and makes the generated insights available for visualization through Power BI.

This repository primarily contains the Python components developed as part of the complete solution.

---

## Problem Statement

Organizations often manage critical resources across disconnected systems, making it difficult to monitor utilization, identify abnormal patterns, and make informed operational decisions.

This project demonstrates how enterprise data integration, cloud storage, and LLM-assisted analytics can be combined into a single automated workflow for resource monitoring and business intelligence.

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

## Repository Scope

This repository contains the Python scripts developed for the analytics layer of the project.

The complete solution also included:

- Informatica Intelligent Cloud Services (IICS) taskflows and orchestration
- ETL mappings and transformations
- Snowflake data storage
- Power BI dashboards

These enterprise components are not fully represented in this repository.

---

## My Contributions

This project was developed collaboratively by a three-member team.

My primary responsibilities included:

- Designing the overall solution architecture.
- Developing the Python data generation scripts.
- Building AI scripts for forecasting, anomaly detection, and insight generation.
- Designing the workflow orchestrated through Informatica Intelligent Cloud Services (IICS).
- Integrating Python analytics with Snowflake.

Power BI dashboard development was completed by another team member.

---

## Key Features

- Automated enterprise data pipeline
- Resource utilization forecasting
- Anomaly detection
- LLM-generated operational insights
- Interactive Power BI dashboards
- End-to-end workflow orchestration using Informatica IICS

---

## Technology Stack

### Programming

- Python

### Enterprise Integration

- Informatica Intelligent Cloud Services (IICS)

### Data Storage

- Snowflake

### AI

- OpenAI API

### Visualization

- Power BI

---

## Screenshots

### Dashboard Overview

![](https://github.com/Akhil-0190/critical-resource-management/blob/main/image1.png)

### Analytics Dashboard

![](https://github.com/Akhil-0190/critical-resource-management/blob/main/image2.png)

---

## Engineering Highlights

- Designed an end-to-end enterprise analytics workflow integrating ETL, cloud storage, AI, and business intelligence.
- Used IICS as the orchestration layer to automate execution of Python analytics pipelines.
- Generated operational insights using LLM inference on processed resource data.
- Persisted generated insights back into Snowflake for downstream reporting and visualization.

---

## Future Improvements

- Support real-time data ingestion.
- Improve forecasting accuracy with additional operational data.
- Add monitoring and logging for pipeline execution.
- Deploy the analytics pipeline as a cloud-hosted service.
- Extend dashboard capabilities with additional operational metrics.

---

## Acknowledgements

This project was developed collaboratively as part of the **Informatica Integration for AI/GenAI Hackathon 2025**.

My contributions focused on solution architecture, Python development, analytics pipeline implementation, and AI integration.
