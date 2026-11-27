import argparse
import logging
import sys
from src.ingestion import load_and_merge_data
from src.preprocessing import preprocess_and_export

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[logging.StreamHandler(sys.stdout)]
)
logger = logging.getLogger(__name__)

def main():
    parser = argparse.ArgumentParser(description="Automated Economic Data Pipeline")
    parser.add_argument('--input_dir', type=str, default='./data', help='Directory containing raw Excel files')
    parser.add_argument('--output_dir', type=str, default='./results', help='Directory to save cleaned output')
    args = parser.parse_args()

    try:
        raw_df = load_and_merge_data(args.input_dir)
        if raw_df is not None and not raw_df.empty:
            clean_df = preprocess_and_export(raw_df, args.output_dir)
            logger.info("Pipeline executed successfully.")
        else:
            logger.warning("Pipeline stopped: No valid data to process.")
    except Exception as e:
        logger.error(f"Pipeline failed: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()