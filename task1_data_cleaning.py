
import pandas as pd

# Step 1: Load the raw dataset
df = pd.read_csv("dataset/raw_sales_data.csv")

print("ORIGINAL DATASET")
print(df)

# Step 2: Check dataset information
print("\nDATASET INFORMATION")
print(df.info())

# Step 3: Check missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# Step 4: Remove duplicate records
df = df.drop_duplicates()

# Step 5: Handle missing values
df["Customer_Name"] = df["Customer_Name"].fillna("Unknown")
df["Quantity"] = df["Quantity"].fillna(df["Quantity"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["City"] = df["City"].fillna("Unknown")

# Step 6: Fix text formatting
df["Customer_Name"] = df["Customer_Name"].str.strip().str.title()
df["Product"] = df["Product"].str.strip().str.title()
df["Category"] = df["Category"].str.strip().str.title()
df["City"] = df["City"].str.strip().str.title()

# Step 7: Save cleaned dataset
df.to_csv("outputs/cleaned_sales_data.csv", index=False)

# Step 8: Display cleaned data
print("\nCLEANED DATASET")
print(df)

print("\nCLEANING COMPLETED SUCCESSFULLY!")

# Step 9: Verify cleaned dataset

print("\nFINAL DATA QUALITY REPORT")

print("Total Rows:", len(df))
print("Total Columns:", len(df.columns))

print("\nRemaining Missing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:", df.duplicated().sum())

print("\nCleaned Dataset Saved Successfully!")
