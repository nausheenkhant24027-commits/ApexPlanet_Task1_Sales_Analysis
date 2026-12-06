
import pandas as pd
from pathlib import Path

# Find the project folder
project_folder = Path(__file__).resolve().parent.parent

# Find CSV files in Raw Data
raw_folder = project_folder / "01_Raw_Data"
csv_files = list(raw_folder.glob("*.csv"))

if not csv_files:
    print("No CSV file found in 01_Raw_Data!")
else:
    file_path = csv_files[0]

    # Read the dataset
    df = pd.read_csv(file_path)

    print("\n--- DATASET PREVIEW ---")
    print(df.head(10))

    print("\n--- DATASET SHAPE ---")
    print("Rows and columns:", df.shape)

    print("\n--- COLUMN NAMES ---")
    print(df.columns.tolist())

    print("\n--- DATA TYPES ---")
    print(df.dtypes)

    print("\n--- MISSING VALUES ---")
    print(df.isnull().sum())

    print("\n--- DUPLICATE ROWS ---")
    print(df.duplicated().sum())

    print("\n--- NUMERICAL SUMMARY ---")
    print(df.describe())

    print("\nDataset inspection completed!")
