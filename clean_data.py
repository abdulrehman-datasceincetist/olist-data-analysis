import pandas as pd

# 1. Saved Master CSV load karo
print("[INFO] Loading df_master.csv...")
df = pd.read_csv("df_master.csv")
print(f"Initial Shape: {df.shape}")

# 2. Missing Values Summary
print("\n--- 🔍 MISSING VALUES SUMMARY (BEFORE) ---")
missing_data = pd.DataFrame({
    'Missing_Count': df.isnull().sum(),
    'Percentage': (df.isnull().sum() / len(df)) * 100
})
print(missing_data[missing_data['Missing_Count'] > 0].sort_values(by='Missing_Count', ascending=False))

# 3. Missing Values Treatment
print("\n[INFO] Cleaning missing values...")
# Text columns jinme null hain unhe 'Unknown' se fill kar rahe hain
if 'product_category_name_english' in df.columns:
    df['product_category_name_english'] = df['product_category_name_english'].fillna('Unknown')

if 'product_category_name' in df.columns:
    df['product_category_name'] = df['product_category_name'].fillna('Unknown')


# Physical properties aur lengths ko unke Median se fill karo
num_cols = [
    'product_name_lenght', 
    'product_description_lenght', 
    'product_photos_qty',
    'product_weight_g',
    'product_length_cm',
    'product_height_cm',
    'product_width_cm'
]

for col in num_cols:
    if col in df.columns:
        median_val = df[col].median()
        df[col] = df[col].fillna(median_val)

# -------------------------------------------------------------
# STEP 3: Review Scores Handling
# -------------------------------------------------------------
if 'review_score' in df.columns:
    df['review_score'] = df['review_score'].fillna(df['review_score'].median())

# Review comment titles/messages missing hon toh empty text 'No Comment' rakh do
for col in ['review_comment_title', 'review_comment_message']:
    if col in df.columns:
        df[col] = df[col].fillna("No Comment")

# 4. Datetime Formatting (String to Datetime object)
print("[INFO] Converting date columns to datetime objects...")
date_cols = [
    'order_purchase_timestamp',
    'order_approved_at',
    'order_delivered_carrier_date',
    'order_delivered_customer_date',
    'order_estimated_delivery_date'
]

for col in date_cols:
    if col in df.columns:
        df[col] = pd.to_datetime(df[col])

# 5. Verification & Final Check
print("\n--- 🔍 VERIFICATION ---")
print("Date Column Types:")
print(df[date_cols].dtypes)


# Check karein kitni rows bilkul ek jaisi hain
print("Duplicate Rows:", df.duplicated().sum())

# Bilkul exact duplicate rows ko drop karein
df = df.drop_duplicates(keep='first')


# Review ID missing ho toh 'No Review' fill kar do
if 'review_id' in df.columns:
    df['review_id'] = df['review_id'].fillna("No Review")


# 6. Cleaned File Save karo
df.to_csv("df.csv", index=False)
missing = df.isnull().sum()
print("Remaining Missing Values:")
print(missing[missing > 0]) 








