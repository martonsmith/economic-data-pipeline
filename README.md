\# Automated Economic Data Pipeline



\## Overview

This project is a modular, automated Python data pipeline designed to ingest, clean, transform, and export macroeconomic data (GDP, Unemployment, Real Interest Rates) for over 200 countries (2000–2021). 



It was refactored from a manual, monolithic desktop script into a modern CLI-driven pipeline, showcasing best practices in \*\*Data Engineering, Data Governance, and Automation\*\*.



\## Features

\* \*\*Automated Ingestion:\*\* Automatically detects and reads all `.xlsx` and `.csv` files in the `data/` directory.

\* \*\*Data Validation:\*\* Validates the presence of required schema columns (e.g., `Country Name`) and logs warnings for invalid files.

\* \*\*Transformation:\*\* Melts "Wide" format Excel files (Years as columns) into a "Long" format, creating a unified database ready for BI tools.

\* \*\*Data Governance \& Imputation:\*\* Applies linear interpolation to handle missing macroeconomic values, ensuring a complete dataset without nulls.

\* \*\*Logging:\*\* Implements structured logging for auditing, error tracking, and process visibility.

\* \*\*Power BI Ready:\*\* Exports a clean, merged `.csv` file optimized for immediate ingestion into Power BI or Microsoft Fabric.



\## Architecture

```text

├── data/                  # Place raw Excel/CSV files here

├── results/               # Output directory for cleaned data

├── src/

│   ├── ingestion.py       # Data loading, validation, and merging

│   └── preprocessing.py   # Data cleaning, imputation, and export

├── main.py                # CLI Orchestrator and logging setup

├── requirements.txt       # Project dependencies

└── README.md

