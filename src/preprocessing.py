import os
import logging
import pandas as pd

logger = logging.getLogger(__name__)

def preprocess_and_export(df: pd.DataFrame, output_dir: str):
    logger.info("Starting preprocessing and imputation...")
    
    id_cols = ['Country Name', 'Year']
    numeric_cols = [c for c in df.columns if c not in id_cols]
    
    logger.info("Applying interpolation for missing values...")
    # Replace sklearn with Pandas interpolation (fills missing data safely)
    df_imputed = df.copy()
    df_imputed[numeric_cols] = df_imputed[numeric_cols].interpolate(method='linear', limit_direction='both')
    
    # Fill any remaining NaNs at the edges with 0 (or you can drop them)
    df_imputed[numeric_cols] = df_imputed[numeric_cols].fillna(0)
    
    # Sort for clean output
    final_df = df_imputed.sort_values(by=['Country Name', 'Year']).reset_index(drop=True)
    
    os.makedirs(output_dir, exist_ok=True)
    export_path = os.path.join(output_dir, "cleaned_economic_data.csv")
    final_df.to_csv(export_path, index=False)
    
    logger.info(f"Data successfully exported to {export_path}. Ready for Power BI.")
    return final_df