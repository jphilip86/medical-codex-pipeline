import polars as pl
import pandas as pd
from pathlib import Path


def save_to_formats(df, base_filename):
    output_dir = Path("C:/Users/knigh/Downloads/PROJECTS/medical-codex-pipeline/output/csv/")
    output_dir.mkdir(parents=True, exist_ok=True)
    filepath = output_dir / base_filename
    if isinstance(df, pd.DataFrame):
        df.to_csv(filepath, index=False)
    elif isinstance(df, pl.DataFrame):
        df.write_csv(str(filepath))
    else:
        raise TypeError("df must be a pandas or polars DataFrame")
    print(f"Saved to {filepath}")