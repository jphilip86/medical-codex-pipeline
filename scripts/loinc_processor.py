import sys
import os

# Adding the parent directory of the current file to the system path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import pandas as pd 

# Import shared utility function for saving DataFrames to CSV
from utils.common_functions import save_to_formats

## Input/Loinc.csv
loinc = pd.read_csv('C:/Users/knigh/Downloads/PROJECTS/medical-codex-pipeline/input/Loinc.csv')

### Info to describe 
loinc.info()

### Strings 
loinc.STATUS.value_counts()

### print first row
loinc.iloc[0]

#### Check potential column names that we think we want to keep: LOINC_NUM, DefinitionDescription
loinc.LOINC_NUM
loinc.LONG_COMMON_NAME

list_cols = ['LOINC_NUM', 'LONG_COMMON_NAME']

loinc_small = loinc[['LOINC_NUM', 'LONG_COMMON_NAME']]
loinc_small = loinc[list_cols]

loinc_small['last_updated'] = pd.to_datetime('now').strftime('%Y-%m-%d')

# loinc_small = loinc_small.rename(columns={})

loinc_small = loinc_small.rename(columns={
    'LOINC_NUM': 'code',
    'LONG_COMMON_NAME': 'description',
})

file_output_path = 'output/csv/loinc_small.csv'

# save to csv with reusable function

save_to_formats(loinc_small, "loinc_small.csv")
