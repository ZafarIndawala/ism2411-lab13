ISM2411 Lab 13 — First DataFrame — Retail Sales Explorer

Name: Zafar Indawala

Semester: Fall 2026

Instructor: Markum Reed

About This Repo
This repository contains my Lab 13 submission for ISM2411. The script explore.py uses pandas to load, filter, analyze, and save retail sales data from retail_sales.csv. The script demonstrates basic DataFrame operations including filtering rows, sorting values, creating new columns, selecting columns, and exporting data to a new CSV file.

Files
explore.py: Exercises 1–8
data/retail_sales.csv: input dataset containing 5,000 retail sales records
data/explored.csv: output file created in Exercise 8
.gitignore: Python and OS exclusions
Exercises
Exercise 1: Load the Data
Loaded retail_sales.csv using pandas and displayed the first five rows, shape, column names, and data types.

Exercise 2: Filter by Region
Created a DataFrame containing only records where the region is South and displayed the row count and first five rows.

Exercise 3: Top 5 by Revenue
Sorted the dataset by revenue in descending order and displayed the five highest revenue records.

Exercise 4: Two-Condition Filter
Filtered the data to show only South region records with revenue greater than 1000.

Exercise 5: New Column
Created a per_unit column by dividing revenue by quantity and calculated the mean per-unit price.

Exercise 6: Unique Values
Displayed all unique region values and counted how many times each region appeared in the dataset.

Exercise 7: Select Columns
Created a new DataFrame containing only the region, product, and revenue columns.

Exercise 8: Save CSV
Saved the updated DataFrame as data/explored.csv and verified that the file was created successfully.

How to Run
Open a terminal in this folder and run:

python explore.py
