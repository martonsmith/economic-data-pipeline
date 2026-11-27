# Economic Data Pipeline

An automated, modular Python data pipeline designed to ingest, validate, transform, and export macroeconomic indicators for 200+ countries (2000–2021). The system is built for downstream BI consumption, preparing "messy" raw economic data for immediate use in Power BI or Microsoft Fabric.

## What's Working
- Automated ingestion of all `.xlsx` and `.csv` files from a designated `data/` folder
- Schema validation to ensure required columns (like `Country Name`) exist
- Wide-to-Long transformation (melting years into a unified database format)
- Data Governance & Imputation (linear interpolation to fill missing data)
- Structured logging for full audit trails and error tracking
- Clean, BI-ready CSV export optimized for Power BI / SAP Analytics Cloud

## Tech Stack
- Python 3.12+
- Pandas for data manipulation
- OpenPyXL for Excel file I/O
- Git for version control

## Getting Started

### Prerequisites
- Python 3.12 or higher installed on your system

### Installation
```bash
# Create virtual environment
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Mac/Linux

# Install dependencies
pip install pandas openpyxl
Running the Pipeline
Place your raw .xlsx or .csv files into the data/ directory, then run the orchestrator:

bash
python main.py --input_dir ./data --output_dir ./results
The cleaned, merged dataset will be generated in results/cleaned_economic_data.csv.

How It Works
1. Ingestion & Validation
The pipeline scans the data/ directory and reads all Excel and CSV files. It validates that each file contains the required schema (e.g., Country Name). If a file is malformed or missing required columns, it skips the file and logs a warning instead of crashing the pipeline.

2. Wide-to-Long Transformation
Raw economic data often arrives in a "Wide" format (Years 2000–2021 as separate columns). The pipeline melts this data into a normalized "Long" format (one Year column, one Value column). This makes it possible to merge multiple disparate indicators (GDP, Unemployment, Interest Rates) into a single cohesive dataset.

3. Data Governance & Imputation
Missing data is a reality in macroeconomic datasets. To ensure a complete dataset without dropping observations, the pipeline applies linear interpolation (forward and backward) to fill missing values in numeric columns.

4. Export
The final dataframe is sorted by Country and Year and exported as a clean .csv file. This output is explicitly designed to be a single source of truth for Power BI dashboards.



Project Structure
text
economic-data-pipeline/
├── data/                  # Place raw Excel/CSV files here
├── results/               # Output directory for cleaned data
├── src/
│   ├── __init__.py
│   ├── ingestion.py       # Data loading, validation, and merging
│   └── preprocessing.py   # Data cleaning, imputation, and export
├── main.py                # CLI orchestrator and logging setup
├── requirements.txt       # Project dependencies
├── .gitignore             # Excludes venv, data, and results
└── README.md



Design Decisions:

Why CLI instead of a GUI (Tkinter)?
The original prototype used a manual Tkinter file-picker. For a production environment, this pipeline was refactored into a CLI tool using argparse. This allows the script to be run automatically on a schedule (e.g., via Windows Task Scheduler or a cron job) without human intervention.

Why Pandas Interpolation instead of Scikit-Learn?
While KNN imputation (used in the earlier prototype) is powerful, built-in Pandas linear interpolation was chosen for this production pipeline. It minimizes dependency weight, improves execution speed, and avoids DLL conflicts (such as the _linalg_pyrhran error) that can occur when deploying Scikit-Learn on restrictive Windows environments.


Logging over Printing
The pipeline uses Python’s built-in logging module rather than print(). This provides a timestamped, structured audit trail of what files were processed and any data anomalies encountered, which is essential for Data Governance.


Assumptions & Limitations:

The script assumes the first column of every Excel file is the Country Name.

Linear interpolation assumes a linear trend between known data points, which may not perfectly reflect real-world economic shocks.

The pipeline currently overwrites the output file on every run (idempotent by design for scheduled batch jobs).

No automated unit tests are included yet.


Future Improvements:

Implement pytest to add unit tests for the ingestion and preprocessing logic.

Containerize the pipeline using Docker for easier deployment across environments.

Add integration with the World Bank API to automatically fetch the latest data rather than relying on manual Excel downloads.

Build an automated Power BI dashboard that refreshes directly from the results/ folder.



Contact
GitHub: @martonsmith
Email: martonsmith@proton.me

