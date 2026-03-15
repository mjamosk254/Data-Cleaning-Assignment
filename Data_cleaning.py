#Exploration
import pandas as pd

#load the data
df=pd.read_csv("sales_dataset.csv")

#check the shape of the dataset b4 cleaning
print(f"shape:{df.shape}")

#check which columns have missing values
missing_values=df.isnull().sum()
print(missing_values[missing_values>0])
print(df.isnull().sum())

#how many duplicates rows exit in the dataset?
duplicates=df.duplicated().sum()
print(f"Number of duplicate rows:{duplicates}")
print(df.duplicated().sum())

#fill missing values i.e Region with "unknown", Discount with 0, SalesRep with "Unassigned"
df["Region"] = df["Region"] .fillna("Unknown")
print(df.isnull().sum())

df["Discount"] = df["Discount"] .fillna(0)
print(df.isnull().sum())

df["SalesRep"] = df["SalesRep"] .fillna("Unassigned")
print(df.isnull().sum())

#print duplicate rows
print(df.duplicated().sum())

#remove duplicate rows and then print the data shape
df=df.drop_duplicates()
print(df.duplicated().sum())
print(f"shape:{df.shape}")

#fix casting and whitespace in Region & SalesRep
df["Region"]=df["Region"].str.strip().str.title()
df["SalesRep"]=df["SalesRep"].str.strip().str.title()

print(df["Region"].str.strip().str.title())
print(df["Region"].unique())

print(df["SalesRep"].str.strip().str.title())
print(df["SalesRep"].unique())

#check minimum value in quantity
min_quantity=df["Quantity"].min()
print(f"Minimum Quantity:{min_quantity}")

#check for any negative & Zero quantities

#adda 40% profit column of TotalSale
print(df.columns)
df["Profit"]=df["TotalSale"]*0.4
print(df.columns)

#which region has the highest Total sale?
print(df.groupby("Region")["TotalSale"].sum()) 
region_sales = df.groupby('Region')['TotalSale'].sum().sort_values(ascending=False)
print(region_sales)

#grouping sales by region
print(df.groupby("Region")["TotalSale"].sum())

#which productsold the most
print(df.groupby("Product")["Quantity"].sum())
product_units = df.groupby('Product')['Quantity'].sum().sort_values(ascending=False)
print(product_units)

#how many orders are in each status category
status_counts = df['Status'].value_counts()
print(status_counts)
print(df["Status"].value_counts())

#what is the total revenue and average sale amount?
print(df["TotalSale"].sum())

#calculating average sale
print(df["TotalSale"].mean())

#save the cleaned dataset
df.to_csv("sales_dataset_clean.csv",index=False)
print("clean file saved")