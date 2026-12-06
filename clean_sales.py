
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

    print("Original dataset:", df.shape)

    # 1. Remove completely duplicated rows
    df = df.drop_duplicates()

    # 2. Remove extra spaces from column names
    df.columns = df.columns.str.strip()

    # 3. Clean text columns
    for column in df.select_dtypes(include="object").columns:
        df[column] = df[column].str.strip()

    # 4. Standardize product names
    if "Product" in df.columns:
        df["Product"] = df["Product"].str.title()

    # 5. Convert numeric columns safely
    for column in ["Quantity", "Sales", "Profit"]:
        if column in df.columns:
            df[column] = pd.to_numeric(
                df[column], errors="coerce"
            )

    # 6. Display missing values for review
    print("\nMissing values after basic cleaning:")
    print(df.isnull().sum())

    # Save cleaned dataset
    output_folder = project_folder / "03_Cleaned_Data"
    output_folder.mkdir(exist_ok=True)

    output_file = output_folder / "cleaned_sales.csv"
    df.to_csv(output_file, index=False)

    print("\nCleaned dataset saved!")
    print("Final dataset size:", df.shape)
