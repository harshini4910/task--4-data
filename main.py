import pandas as pd
import matplotlib.pyplot as plt
import os

# Load dataset
file_path = r"C:\Users\Suresh S\OneDrive\Desktop\task 4\data.csv"
if not os.path.exists(file_path):
    raise FileNotFoundError(f"File not found: {file_path}")

df = pd.read_csv(file_path)

# Show available columns
print("Columns in dataset:", df.columns.tolist())

# --- Data Cleaning ---
# Fill missing values for all numeric columns
numeric_cols = df.select_dtypes(include='number').columns
df[numeric_cols] = df[numeric_cols].fillna(df[numeric_cols].mean())

# Remove duplicates
df = df.drop_duplicates()

# Standardize Region column if it exists
if 'Region' in df.columns:
    df['Region'] = df['Region'].astype(str).str.title()

# Convert Date column if it exists
if 'Date' in df.columns:
    df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
    df = df.dropna(subset=['Date'])

# --- Automated Reporting ---
print("\nSummary Report:\n", df.describe(include='all'))

# If Region + a numeric column exist, group by Region
if 'Region' in df.columns and len(numeric_cols) > 0:
    target_col = numeric_cols[0]  # use first numeric column
    region_summary = df.groupby('Region')[target_col].sum()
    print(f"\n{target_col} by Region:\n", region_summary)

    # --- Visualization ---
    plt.figure(figsize=(8,5))
    region_summary.plot(kind='bar', color='skyblue', edgecolor='black')
    plt.title(f"{target_col} by Region")
    plt.xlabel("Region")
    plt.ylabel(f"Total {target_col}")
    plt.tight_layout()
    plt.savefig("report_by_region.png")
    plt.show()
