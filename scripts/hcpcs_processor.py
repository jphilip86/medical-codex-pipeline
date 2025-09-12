import sys
import os

# Add the parent directory of the current file to the system path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# Now you can import modules from the 'utils' directory
from utils.common_functions import save_to_formats



import pandas as pd

# Path to the HCPCS text file
file_path = "C:/Users/knigh/Downloads/PROJECTS/medical-codex-pipeline/input/HCPC2025_OCT_ANWEB.txt"

# Import shared utility function for saving DataFrames to CSV
from utils.common_functions import save_to_formats

# Read the file into a DataFrame
# The file appears to be fixed-width formatted, so we'll use read_fwf

# Adjusting colspecs based on actual column widths
colspecs = [(0, 11), (11, 90), (90, 180), (180, 200), (200, 220), (220, 240), (240, 260), (260, 280)]
column_names = [
    "Code", "Description1", "Description2", "Type", "Unknown1", "Unknown2", "Unknown3", "Unknown4"
]
df = pd.read_fwf(file_path, colspecs=colspecs, names=column_names)


# Save the DataFrame to a CSV file using the reusable function
save_to_formats(df, "HCPC2025_OCT_ANWEB.csv")
