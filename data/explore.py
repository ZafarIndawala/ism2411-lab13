
# Self-Assessment
#
# 1. What does a boolean filter do in plain English?
#
# A boolean filter selects only the rows that meet a certain condition.
# For example, df[df['region'] == 'South'] returns only the rows where
# the region is South and excludes all other rows.
#
# 2. What is the difference between df["revenue"] and df[["revenue"]]?
#
# df["revenue"] returns a Series (one column of data).
#
# df[["revenue"]] returns a DataFrame (a table with one column).
#
# The distinction matters when working with functions that require a
# DataFrame instead of a Series or when selecting multiple columns.
#
# 3. If a colleague who only knows Excel asked you why you would choose
# pandas for this task, what is the single most compelling reason?
#
# I would choose pandas because it can quickly analyze and manipulate
# thousands of rows of data using code, making repetitive tasks much
# faster and more efficient than doing them manually in Excel.

print("--- Exercise 1 ---")

import pandas as pd
import os

df = pd.read_csv('data/retail_sales.csv')

print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)

print("--- Exercise 2 ---")

south = df[df['region'] == 'South']

print(len(south))
print(south.head())

print("\n--- Exercise 3 ---")

top5 = df.sort_values('revenue', ascending=False).head(5)

print(top5)

print("\n--- Exercise 4 ---")

big_south = df[
    (df['region'] == 'South') &
    (df['revenue'] > 1000)
]

print(len(big_south))
print(big_south.head())

print("\n--- Exercise 5 ---")

df['per_unit'] = df['revenue'] / df['quantity']

print(df.head())

print("\nMean Per Unit Price:")
print(df['per_unit'].mean())

print("\n--- Exercise 6 ---")

print("\nUnique Regions:")
print(df['region'].unique())

print("\nRegion Counts:")
print(df['region'].value_counts())

print("\n--- Exercise 7 ---")

small_df = df[['region', 'product', 'revenue']]

print(small_df.shape)
print(small_df.head())

print("\n--- Exercise 8 ---")

df.to_csv('data/explored.csv', index=False)

print("File Saved.")

print(os.path.exists('data/explored.csv'))

saved = pd.read_csv('data/explored.csv')

print(saved.head())