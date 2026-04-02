import pandas as pd

# Load data
df = pd.read_csv("file.csv")

# Fix column names (IMPORTANT)
df.columns = df.columns.str.strip()

# Drop rows with missing CustomerID
df.dropna(subset=['CustomerID'], inplace=True)

# Fill missing values
df.fillna({
    'Discount_pct': 0,
    'Coupon_Code': "No Coupon"
}, inplace=True)

# Remove duplicates
df.drop_duplicates(inplace=True)

# Clean string columns
df['Location'] = df['Location'].str.lower().str.strip()

# Convert date column (if exists)
if 'Transaction_Date' in df.columns:
    df['Transaction_Date'] = pd.to_datetime(df['Transaction_Date'], errors='coerce')

#  Check info
df.info()

# Check missing values
print(df.isnull().sum())

#  Save cleaned data
df.to_csv("cleaned_data.csv", index=False)

print("Data Cleaning Completed Successfully!")