# Nova Retail -- Digital Marketing Analysis

```{=html}
<p align="center">
```
`<strong>`{=html}End-to-end data analytics project using Python, SQL
concepts, and Power BI`</strong>`{=html}
```{=html}
</p>
```
```{=html}
<p align="center">
```
`<img src="https://img.shields.io/badge/Python-Data%20Cleaning-blue?logo=python" alt="Python">`{=html}
`<img src="https://img.shields.io/badge/Power%20BI-Dashboard-yellow?logo=powerbi" alt="Power BI">`{=html}
`<img src="https://img.shields.io/badge/Pandas-Data%20Preparation-150458?logo=pandas" alt="Pandas">`{=html}
`<img src="https://img.shields.io/badge/Git-GitHub-black?logo=git" alt="Git and GitHub">`{=html}
```{=html}
</p>
```

------------------------------------------------------------------------

## 📌 Table of Contents

-   [Project Overview](#-project-overview)
-   [Business Objectives](#-business-objectives)
-   [Tools and Technologies](#-tools-and-technologies)
-   [Project Workflow](#-project-workflow)
-   [Data Sources](#-data-sources)
-   [Data Processing](#-data-processing)
-   [Data Mart](#-data-mart)
-   [Power BI Dashboard](#-power-bi-dashboard)
-   [Key Metrics](#-key-metrics)
-   [Repository Structure](#-repository-structure)
-   [How to Run the Project](#-how-to-run-the-project)
-   [Data Availability](#-data-availability)
-   [Key Learning Outcomes](#-key-learning-outcomes)

------------------------------------------------------------------------

## 📊 Project Overview

The **Nova Retail Digital Marketing Analysis** project focuses on
analysing marketing campaign performance across multiple advertising
channels and connecting marketing activity with leads and sales
outcomes.

The project follows an end-to-end analytics workflow: raw data
inspection, data cleaning and transformation with Python, data model and
data mart preparation, and interactive dashboard development in Power
BI.

The goal is to turn multiple raw datasets into a structured analytical
solution that helps understand marketing performance and supports
data-driven business decisions.

## 🎯 Business Objectives

-   Analyse campaign performance across digital and offline marketing
    channels.
-   Compare marketing spend and sales outcomes across channels.
-   Understand lead generation and the conversion funnel.
-   Evaluate campaign performance by geography and device.
-   Identify high-performing channels and areas that may need
    improvement.
-   Present important performance indicators in an interactive Power BI
    dashboard.

## 🛠️ Tools and Technologies

  Tool / Technology   Purpose
  ------------------- ----------------------------------------------------
  Python              Data cleaning, transformation and automation
  Pandas              Data manipulation and preparation
  NumPy               Numerical operations
  Jupyter Notebook    Exploration and experimentation
  Parquet             Storage of intermediate and processed datasets
  Power BI            Data modelling, analysis and dashboard development
  DAX                 Measures and calculated metrics
  Git & GitHub        Version control and project documentation

## 🔄 Project Workflow

``` mermaid
flowchart TD
    A[Raw CSV Datasets] --> B[Data Profiling]
    B --> C[Data Cleaning and Transformation]
    C --> D[Interim Parquet Files]
    D --> E[Data Model Creation]
    E --> F[Data Mart Creation]
    F --> G[Power BI Data Model]
    G --> H[DAX Measures and Analysis]
    H --> I[Interactive Dashboard]
    I --> J[Business Insights]
```

## 📁 Data Sources

The project uses eight datasets covering digital and offline
advertising, leads, and sales:

  Dataset          Description
  ---------------- --------------------------------------
  Facebook Ads     Facebook advertising campaign data
  Google Ads       Google advertising campaign data
  Instagram Ads    Instagram advertising campaign data
  YouTube Ads      YouTube advertising campaign data
  Television Ads   Television advertising campaign data
  Theatre Ads      Theatre advertising campaign data
  Leads            Lead generation data
  Sales Orders     Sales transaction data

## 🧹 Data Processing

The data preparation workflow includes:

1.  **Data profiling** -- inspecting tables, columns, data types,
    missing values, duplicates and data quality issues.
2.  **Data cleaning** -- handling identified data quality issues and
    standardising values.
3.  **Data transformation** -- preparing consistent fields and formats
    for analysis.
4.  **Intermediate storage** -- saving cleaned datasets in Parquet
    format.
5.  **Data modelling** -- preparing dimension and fact tables for
    reporting.
6.  **Data mart creation** -- combining the required analytical data
    into reporting-ready tables.

Python scripts and notebooks are included in this repository to document
the preparation workflow.

## 🧱 Data Mart

The analytical model is organised into dimension and fact tables.

### Dimension tables

-   `dim_campaign`
-   `dim_channel`
-   `dim_date`
-   `dim_device`
-   `dim_geo`

### Fact tables

-   `fact_ads`
-   `fact_leads`
-   `fact_sales`

The dimensions provide descriptive context for analysing the measures
stored in the fact tables.

## 📈 Power BI Dashboard

The Power BI report is organised into five pages:

  -----------------------------------------------------------------------
  Page                                Focus
  ----------------------------------- -----------------------------------
  Executive Summary                   High-level view of overall
                                      marketing performance

  Channel Performance                 Compare performance across
                                      marketing channels

  Funnel Analysis                     Explore the lead and conversion
                                      journey

  Geography & Device Analysis         Analyse performance by location and
                                      device

  Details Table                       Inspect detailed records and
                                      supporting figures
  -----------------------------------------------------------------------

> **Dashboard preview:** Add your Power BI dashboard screenshots to a
> folder such as `dashboard/screenshots/`, then replace the example path
> below with the actual image filename.

```{=html}
<!-- Example:
![Executive Summary Dashboard](dashboard/screenshots/executive_summary.png)
-->
```
## 📌 Key Metrics

The report is designed to analyse metrics such as:

-   **Total Revenue** -- revenue generated from sales.
-   **Marketing Spend** -- advertising expenditure.
-   **Total Leads** -- number of leads generated.
-   **ROAS (Return on Ad Spend)** -- revenue generated relative to
    advertising spend.
-   **CAC (Customer Acquisition Cost)** -- acquisition cost per
    customer, based on the project's defined calculation.
-   **Conversion Rate** -- percentage of leads that convert, based on
    the project's defined funnel logic.

Metric definitions and calculations should be interpreted according to
the DAX measures and business rules used in the report.

## 🗂️ Repository Structure

``` text
Nova-Retail-Digital-Marketing-Analysis/
│
├── 01_Data/
│   └── 01_raw_data/
│       ├── Facebook Ads
│       ├── Google Ads
│       ├── Instagram Ads
│       ├── Leads
│       ├── Sales Orders
│       ├── Television Ads
│       ├── Theatre Ads
│       └── YouTube Ads
│
├── dashboard/
│   └── Power BI report and related files
│
├── notebooks/
│   └── Jupyter notebooks
│
├── scripts/
│   ├── Data cleaning and transformation
│   ├── Data model creation
│   └── Data mart creation
│
├── .gitignore
├── README.md
└── requirements.txt
```

*The structure above is a guide. Folder and file names may differ
slightly from the current repository.*

## ▶️ How to Run the Project

### 1. Clone the repository

``` bash
git clone https://github.com/Madhan077/Nova-Retail-Digital-Marketing-Analysis.git
```

### 2. Open the project folder

``` bash
cd Nova-Retail-Digital-Marketing-Analysis
```

### 3. Create a virtual environment (recommended)

``` bash
python -m venv .venv
```

Activate it on Windows PowerShell:

``` powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

``` bash
pip install -r requirements.txt
```

### 5. Run the workflow

Open the notebooks to explore the analysis, or run the Python scripts in
the intended workflow order.

> Check the actual filenames in the `scripts/` folder before running
> commands. The interim and processed datasets are generated by the
> workflow and are not included in this repository.

## 📦 Data Availability

This repository includes the original raw datasets used in the project.
Interim and processed datasets are not included because they are
generated during the data preparation workflow and may be large.

Run the relevant scripts to recreate the generated datasets locally.

Please use and redistribute the supplied datasets only in accordance
with the applicable data permissions and privacy requirements.

## 💡 Key Learning Outcomes

Through this project, I practised:

-   Working with multiple related datasets.
-   Performing data profiling and data quality checks.
-   Cleaning and transforming data using Python.
-   Using Parquet for intermediate data storage.
-   Designing dimension and fact tables for analytics.
-   Building a reporting-focused data mart.
-   Creating Power BI reports and DAX measures.
-   Communicating analytical results through dashboard pages.
-   Organising a data analytics project using Git and GitHub.

------------------------------------------------------------------------

## 👨‍💻 Author

**Madhan**

Aspiring Data Analyst

-   GitHub: [Madhan077](https://github.com/Madhan077)

------------------------------------------------------------------------

```{=html}
<p align="center">
```
`<em>`{=html}Trust the Process, Not the Result.`</em>`{=html}
```{=html}
</p>
```
