import os
import logging
import pandas as pd

logger = logging.getLogger(__name__)

def load_and_merge_data(data_dir: str) -> pd.DataFrame:
    logger.info(f"Starting data ingestion from: {data_dir}")
    all_files = [f for f in os.listdir(data_dir) if f.endswith(('.xlsx', '.csv'))]
    
    if not all_files:
        logger.error("No Excel or CSV files found in the directory.")
        raise FileNotFoundError(f"No data files found in {data_dir}")

    merged_df = None

    for file in all_files:
        file_path = os.path.join(data_dir, file)
        logger.info(f"Processing file: {file}")
        
        # Read the Excel file
        df = pd.read_excel(file_path)

        # Validate that 'Country Name' exists
        if 'Country Name' not in df.columns:
            logger.warning(f"Skipping {file}: Missing 'Country Name' column.")
            continue

        # Extract metric name (e.g., "Global_GDP_Cleaned.xlsx" -> "GDP")
        base_name = file.replace('.xlsx', '').replace('.csv', '')
        parts = base_name.split('_')
        metric_name = parts[1] if len(parts) >= 2 else parts[0]

        # Melt the DataFrame from Wide to Long format
        # (Turns columns 2000, 2001... into a 'Year' column and a 'Value' column)
        df_melted = df.melt(id_vars=['Country Name'], var_name='Year', value_name=metric_name)

        # Ensure 'Year' is a number and drop empty rows
        df_melted['Year'] = pd.to_numeric(df_melted['Year'], errors='coerce')
        df_melted = df_melted.dropna(subset=['Year'])

        # Merge with the main dataframe
        if merged_df is None:
            merged_df = df_melted
        else:
            merged_df = pd.merge(merged_df, df_melted, on=['Country Name', 'Year'], how='outer')

    if merged_df is not None:
        logger.info(f"Successfully merged data. Shape: {merged_df.shape}")
    return merged_df