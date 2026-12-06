
import pandas as pd
from pathlib import Path

# Locate project folder
project_folder = Path(__file__).resolve().parent.parent

# Load original dataset
raw_folder = project_folder / "01_Raw_Data"
csv_files = list(raw_folder.glob("*.csv"))

if not csv_files:
    print("No CSV file found!")
else:
    df = pd.read_csv(csv_files[0])

    print("===== DATA QUALITY REPORT =====")

    # 1. Missing values
    print("\n1. Missing Values:")
    print(df.isnull().sum())

    # 2. Duplicate records
    print("\n2. Duplicate Records:")
    print(df.duplicated().sum())

    # 3. Data types
    print("\n3. Data Types:")
    print(df.dtypes)

    # 4. Numerical columns
    print("\n4. Numerical Summary:")
    print(df.describe())

    # 5. Negative values
    print("\n5. Negative Values:")
    numeric_df = df.select_dtypes(include="number")
    print((numeric_df < 0).sum())

    # 6. Inconsistent text
    print("\n6. Text Column Review:")
    text_columns = df.select_dtypes(include="object")

    for column in text_columns.columns:
        print(f"\n{column}:")
        print(df[column].value_counts().head(10))

    print("\n===== QUALITY ASSESSMENT COMPLETED =====")
