import pandas as pd
# REFLECTION

# 1. Filling missing values feels the most ambiguous because
# replacing missing information with an average might not be right.
# I would want to know why the information is not there and if
# the average is a fair enough replacement.

# 2. Yes, my comments explain why I made each cleaning decision.
# I explained why I dropped rows with missing order IDs and dates,
# filled in missing quantities, took out duplicates, and erased
# the wrong quantity placeholder.

# 3. I didnt expect to find so many missing customer IDs and
# different date formats. I also noticed negative revenue,
# that shows customer returns and should be kept.

# Load the messy sales data
df = pd.read_csv("data/messy_sales.csv")

# EXERCISE 1: INSPECT THE DATA

print("DATA INFORMATION")
print(df.info())

print("\nMISSING VALUES")
print(df.isnull().sum())

# Data quality issues:
# 1. Order ID has 31 missing values (0.65%).
# 2. Order Date has 25 missing values (0.52%).
# 3. Region has 111 missing values (2.31%).
# 4. Customer ID has 362 missing values (7.54%).
# 5. Unit Price is stored as text instead of a numeric data type.
# 6. Order Date is stored as text instead of datetime.
# EXERCISE 2: STANDARDIZE COLUMN NAMES

df.columns = df.columns.str.lower().str.replace(" ", "_")

print("\nUPDATED COLUMN NAMES")
print(df.columns.tolist())
# EXERCISE 3: HANDLE MISSING VALUES

print("\nSHAPE BEFORE CLEANING")
print(df.shape)

# Drop rows missing order_id or order_date because they are essential
# for identifying and tracking each sale.
df = df.dropna(subset=["order_id", "order_date"])

# Fill missing quantity_sold values with the average quantity.
# This keeps the rows instead of losing sales records.
df["quantity_sold"] = df["quantity_sold"].fillna(df["quantity_sold"].mean())

# Check missing values after cleaning
print("\nSHAPE AFTER CLEANING")
print(df.shape)

print("\nMISSING VALUES AFTER CLEANING")
print(df.isnull().sum())
# EXERCISE 4: FIX DATA TYPES

# Convert order dates to datetime
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")

print("\nDATES THAT BECAME NaT")
print(df["order_date"].isna().sum())

# Remove dollar signs and commas before converting prices to numbers
df["unit_price"] = df["unit_price"].str.replace("$", "", regex=False)
df["unit_price"] = df["unit_price"].str.replace(",", "", regex=False)
df["unit_price"] = df["unit_price"].astype(float)

# Convert quantity sold to integers
df["quantity_sold"] = df["quantity_sold"].astype(int)

# Calculate revenue for each sale
df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)

print("\nUPDATED DATA TYPES")
print(df.dtypes)
# EXERCISE 5: CHECK DUPLICATES

print("\nDUPLICATE ROWS")
print(df.duplicated().sum())

# Remove duplicate rows to avoid counting the same sale twice.
df = df.drop_duplicates()

print("\nSHAPE AFTER REMOVING DUPLICATES")
print(df.shape)
# EXERCISE 6: DESCRIBE THE DATA

print("\nSUMMARY STATISTICS")
print(df.describe())

# Suspicious statistics:
# 1. Negative revenue may represent customer returns or refunds.
#    These are real transactions, so they should be kept.
# 2. A maximum quantity of 9,999 is suspicious because it is a
#    placeholder and not a real order.

# Remove rows with 9,999 because this is an incorrect placeholder.
df = df[df["quantity_sold"] != 9999]

print("\nSHAPE AFTER REMOVING PLACEHOLDERS")
print(df.shape)
# EXERCISE 7: SAVE CLEANED DATA

# Save the cleaned data without the DataFrame index.
df.to_csv("data/clean_sales.csv", index=False)

# Reload the CSV to check the saved file.
df_check = pd.read_csv("data/clean_sales.csv")

print("\nRELOADED CSV INFORMATION")
print(df_check.info())

# Reload again with order_date recognized as a date.
df_check = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])

print("\nRELOADED CSV WITH CORRECT DATE TYPE")
print(df_check.info())