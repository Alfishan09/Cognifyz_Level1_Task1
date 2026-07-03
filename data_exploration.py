# ==========================================
# Level 1 - Task 1: Data Exploration & Preprocessing
# Cognifyz Technologies Internship
# ==========================================

# Import required libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset
df = pd.read_csv("Dataset.csv")

print("Dataset loaded successfully!\n")

# Display first 5 rows
print("=" * 60)
print("First 5 Rows of the Dataset")
print("=" * 60)
print(df.head())

# Display dataset shape
print("\n" + "=" * 60)
print("Dataset Shape")
print("=" * 60)
print(df.shape)

# Display dataset information
print("\n" + "=" * 60)
print("Dataset Information")
print("=" * 60)

df.info()

# Check missing values
print("\n" + "=" * 60)
print("Missing Values")
print("=" * 60)

print(df.isnull().sum())

# Display statistical summary
print("\n" + "=" * 60)
print("Statistical Summary")
print("=" * 60)

print(df.describe())

# Check duplicate rows
print("\n" + "=" * 60)
print("Duplicate Rows")
print("=" * 60)

print("Number of duplicate rows:", df.duplicated().sum())

# Handle missing values
print("\n" + "=" * 60)
print("Handling Missing Values")
print("=" * 60)

df = df.dropna()

print("Missing values after cleaning:")
print(df.isnull().sum())

# Display cleaned dataset shape
print("\n" + "=" * 60)
print("Cleaned Dataset Shape")
print("=" * 60)

print(df.shape)

# ============================================================
# Visualization 1 - Distribution of Aggregate Ratings
# ============================================================

plt.figure(figsize=(8,5))
sns.histplot(df["Aggregate rating"], bins=20, kde=True)

plt.title("Distribution of Aggregate Ratings")
plt.xlabel("Aggregate Rating")
plt.ylabel("Number of Restaurants")

plt.show()

# ============================================================
# Visualization 2 - Top 10 Cities with Most Restaurants
# ============================================================

plt.figure(figsize=(10,6))

top_cities = df["City"].value_counts().head(10)

sns.barplot(x=top_cities.values, y=top_cities.index)

plt.title("Top 10 Cities with Most Restaurants")
plt.xlabel("Number of Restaurants")
plt.ylabel("City")

plt.show()

# ============================================================
# Visualization 3 - Top 10 Cuisines
# ============================================================

plt.figure(figsize=(12,6))

top_cuisines = df["Cuisines"].value_counts().head(10)

sns.barplot(x=top_cuisines.values, y=top_cuisines.index)

plt.title("Top 10 Most Common Cuisines")
plt.xlabel("Number of Restaurants")
plt.ylabel("Cuisine")

plt.tight_layout()
plt.show()