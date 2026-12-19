import pandas as pd

def clean_data(df):
    """Clean a dataset by handling missing values and duplicates."""

    # Remove duplicate rows
    df = df.drop_duplicates()

    # Remove rows with missing values
    df = df.dropna()

    return df