import pandas as pd

# Categories to include
target_categories = [
    "SCIENCE", 
    "SPORTS", 
    "TECH", 
    "FOOD & DRINK", 
    "ARTS", 
    "BUSINESS", 
    "POLITICS"
]

# Load your dataset
df = pd.read_json("News_Category_Dataset_v3.json", lines=True)

# Filter to target categories only
df_filtered = df[df['category'].isin(target_categories)].reset_index(drop=True)

# Take a random subset of 20000 rows from filtered data
df_subset = df_filtered.sample(20000, random_state=42)

# Clean the subset: remove missing headlines or categories
df_clean = df_subset[['headline', 'category']].dropna()
df_clean = df_clean[df_clean['category'].notna()].reset_index(drop=True)

print("Number of rows after cleaning:", len(df_clean))
print("Category distribution before balancing:")
print(df_clean['category'].value_counts())

# Balance the data by undersampling
min_count = df_clean['category'].value_counts().min()
balanced_df = df_clean.groupby('category').sample(n=min_count, random_state=42).reset_index(drop=True)

print("\nNumber of rows after balancing:", len(balanced_df))
print("Category distribution after balancing:")
print(balanced_df['category'].value_counts())

# Save balanced dataset if needed
balanced_df.to_json("News_Category_Dataset_v3_balanced_subset_7cats.json", orient="records", lines=True)