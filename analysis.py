# Simple EDA - House Price Data
# Understanding factors affecting house prices

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("house_price.csv")

print("First 5 rows:")
print(df.head())

print("\nShape of data:", df.shape)

print("\nBasic info:")
print(df.info())

print("\nSummary statistics:")
print(df.describe())

print("\nMissing values:")
print(df.isnull().sum())

# Correlation with Price
print("\nCorrelation with Price_Lakhs:")
print(df.corr(numeric_only=True)["Price_Lakhs"].sort_values(ascending=False))

# Simple plots
plt.figure(figsize=(6,4))
plt.scatter(df["Area_Size"], df["Price_Lakhs"])
plt.xlabel("Area Size (sq ft)")
plt.ylabel("Price (Lakhs)")
plt.title("Area Size vs Price")
plt.savefig("area_vs_price.png")
plt.close()

plt.figure(figsize=(6,4))
plt.scatter(df["Number_of_Rooms"], df["Price_Lakhs"])
plt.xlabel("Number of Rooms")
plt.ylabel("Price (Lakhs)")
plt.title("Rooms vs Price")
plt.savefig("rooms_vs_price.png")
plt.close()

plt.figure(figsize=(6,4))
plt.scatter(df["Location_Rating"], df["Price_Lakhs"])
plt.xlabel("Location Rating")
plt.ylabel("Price (Lakhs)")
plt.title("Location Rating vs Price")
plt.savefig("location_vs_price.png")
plt.close()

plt.figure(figsize=(6,4))
plt.scatter(df["Age_of_House"], df["Price_Lakhs"])
plt.xlabel("Age of House (years)")
plt.ylabel("Price (Lakhs)")
plt.title("Age vs Price")
plt.savefig("age_vs_price.png")
plt.close()

plt.figure(figsize=(6,4))
plt.hist(df["Price_Lakhs"], bins=8)
plt.xlabel("Price (Lakhs)")
plt.ylabel("Number of Houses")
plt.title("Distribution of House Price")
plt.savefig("price_distribution.png")
plt.close()

print("\nPlots saved: area_vs_price.png, rooms_vs_price.png, location_vs_price.png, age_vs_price.png, price_distribution.png")
