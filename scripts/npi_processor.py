import sys
import os

# Adding the parent directory of the current file to the system path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

## import  file as pandas df
import polars as pl
import pandas as pd
import time

# Import shared utility function for saving DataFrames to CSV
from utils.common_functions import save_to_formats

# Define the file path
npi_file_path = "C:/Users/knigh/Downloads/PROJECTS/medical-codex-pipeline/input/npidata_pfile_20050523-20250810.csv"


## just load the first 1000 rows
start_time_polars = time.time()
df_polars = pl.read_csv(npi_file_path, n_rows=1000)
end_time_polars = time.time()
elapsed_time_polars = end_time_polars - start_time_polars
print(elapsed_time_polars)

# Load the data into a pandas DataFrame
start_time_pandas = time.time()
df_pandas = pd.read_csv(npi_file_path, nrows=1000, low_memory=False)
end_time_pandas = time.time()
elapsed_time_pandas = end_time_pandas - start_time_pandas
print(elapsed_time_pandas)



print(f"Successfully loaded {len(df_polars)} records from NPI data")
print(f"Columns: {df_polars.columns}")
print(f"\nDataset shape: {df_polars.shape}")
print(f"\nFirst 5 rows:")
print(df_polars.head())

print(f"\nMemory usage (MB): {df_polars.estimated_size() / 1024**2:.2f}")


df_polars_small = df_polars.select([
    'NPI', 
    'Provider Last Name (Legal Name)'
])

## add in a last_updated column
df_polars_small = df_polars_small.with_columns(
    pl.lit('2025-09-03').alias('last_updated')
)

## rename colummns: code, description, last_updated
df_polars_small = df_polars_small.rename({
    'NPI': 'code',
    'Provider Last Name (Legal Name)': 'description',
    'last_updated': 'last_updated'
})


## save to csv

save_to_formats(df_polars_small, "npi_short.csv")

