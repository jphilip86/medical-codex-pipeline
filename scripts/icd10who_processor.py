import sys
import os

# Adding the parent directory of the current file to the system path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))


## import  file as pandas df

import pandas as pd

# Import shared utility function for saving DataFrames to CSV
from utils.common_functions import save_to_formats

# Define the file path
file_path= "C:/Users/knigh/Downloads/PROJECTS/medical-codex-pipeline/input/icd102019syst_codes.txt"

columns = ['level', 'type', 'usage', 'sort', 'parent', 'code', 'display_code', 
           'icd10_code', 'title_en', 'parent_title', 'detailed_title', 
           'definition', 'mortality_code', 'morbidity_code1', 'morbidity_code2',
           'morbidity_code3', 'morbidity_code4']

df = pd.read_csv(file_path, sep=';', header=None, names=columns)

output_path = 'C:/Users/knigh/Downloads/PROJECTS/medical-codex-pipeline/output/csv/icd102019syst_code2025.csv'



# Save the DataFrame to a CSV file using the reusable function
save_to_formats(df, "icd10WHO2019syst_code2025.csv")

# This line prints a message to the console indicating how many records (rows) were successfully read from the input file.
print(f"Successfully parsed {len(df)} records from {file_path}")
print(f"Saved to {output_path}")
print(f"\nFirst 5 rows:")
print(df.head())
print(df.dtypes)
