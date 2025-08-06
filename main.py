import pandas as pd
import numpy as np

def clean_string_column(df, column_name, to_lower=True, remove_punctuation=True):
    """
    Cleans a string column in a Pandas DataFrame.

    Args:
        df: The Pandas DataFrame.
        column_name: The name of the column to clean.
        to_lower: Convert strings to lowercase (default: True).
        remove_punctuation: Remove punctuation marks (default: True).

    Returns:
        A Pandas DataFrame with the cleaned column.  Returns None if errors occur.
    """
    if column_name not in df.columns:
        print(f"Error: Column '{column_name}' not found in DataFrame.")
        return None
    if not isinstance(df[column_name].iloc[0], str):
        print(f"Error: Column '{column_name}' is not a string column.")
        return None

    try:
        cleaned_column = df[column_name].astype(str)  #Handle potential mixed types
        if to_lower:
            cleaned_column = cleaned_column.str.lower()
        if remove_punctuation:
            cleaned_column = cleaned_column.str.replace('[^a-zA-Z0-9\s]', '', regex=True)
        df[column_name] = cleaned_column
        return df
    except Exception as e:
        print(f"An error occurred during string cleaning: {e}")
        return None


def categorize_numeric_column(df, column_name, bins, labels):
    """
    Categorizes a numeric column into bins.

    Args:
        df: The Pandas DataFrame.
        column_name: The name of the numeric column.
        bins: A list of bin edges.
        labels: A list of labels for the bins.

    Returns:
        A Pandas DataFrame with the categorized column. Returns None if errors occur.
    """
    if column_name not in df.columns:
        print(f"Error: Column '{column_name}' not found in DataFrame.")
        return None
    if not pd.api.types.is_numeric_dtype(df[column_name]):
        print(f"Error: Column '{column_name}' is not a numeric column.")
        return None
    if len(bins) != len(labels) + 1:
        print("Error: The number of bins must be one more than the number of labels.")
        return None

    try:
        df[column_name + '_category'] = pd.cut(df[column_name], bins=bins, labels=labels, right=False)
        return df
    except Exception as e:
        print(f"An error occurred during categorization: {e}")
        return None


# Sample DataFrame
data = {'Name': ['Alice, PhD', 'Bob', 'Charlie!'], 
        'Age': [25, 30, 28], 
        'Score': [85.5, 92, 78.2]}
df = pd.DataFrame(data)

# Example usage
df = clean_string_column(df, 'Name')
df = categorize_numeric_column(df, 'Score', bins=[0, 70, 80, 90, 100], labels=['Low', 'Medium', 'High', 'Excellent'])

print(df)