import sys
import os

# Adding the parent directory of the current file to the system path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))


import polars as pl
from pathlib import Path

# Import shared utility function for saving DataFrames to CSV
from utils.common_functions import save_to_formats

# Define the file path
file_path = Path('C:/Users/knigh/Downloads/PROJECTS/medical-codex-pipeline/input/RXNATOMARCHIVE.RRF')

columns = [
    'rxaui', 'aui', 'str', 'archive_timestamp', 'created_timestamp', 
    'updated_timestamp', 'code', 'is_brand', 'lat', 'last_released', 
    'saui', 'vsab', 'rxcui', 'sab', 'tty', 'merged_to_rxcui'
]
# Load the data into a Polars DataFrame
df = pl.read_csv(
    file_path,
    separator='|',
    has_header=False,
    new_columns=columns,
    truncate_ragged_lines=True
)

# Define the output path
output_path = Path('C:/Users/knigh/Downloads/PROJECTS/medical-codex-pipeline/output/csv/RXNATOMARCHIVE.csv')

# Save the DataFrame to a CSV file using the reusable function
save_to_formats(df, "RXNATOMARCHIVE.csv")

# Print success message
print(f"Successfully parsed {len(df)} records from RXNATOMARCHIVE.RRF")
print(f"Saved to {output_path}")
print(f"Dataset shape: {df.shape}")
print(f"\nFirst 5 rows:")
print(df.head())
print(f"\nMemory usage (MB): {df.estimated_size() / 1024**2:.2f}")