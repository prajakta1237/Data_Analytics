import pandas as pd 
import numpy as np 
import matplotlib.pyplot as plt
import seaborn as sea

df = pd.read_csv("D:/DataAnylitics/Retail_Project/Retail_Working_Data/retail_sales_dirty_Working.csv")
print(df.head(5))


df_clean = df.copy()
print("Data Set Load Sucessfully...!")
print(df_clean.shape)


# Baseline summary

print("Origanl Rows:",len(df_clean))
print('Orignal Columns:',len(df_clean.columns))
print("Oirganl Full-row duplicates:", df_clean.duplicated().sum())
print('\n Orignal Datatypes: ',df_clean.dtypes)
print('Missing Values:',df_clean.isnull().sum())

# Remove space from column names 
df.columns = df.columns.str.strip()
print(df.columns)
print("Columns:", df_clean.shape[1])

print(df_clean.describe(include="all"))

# Remove leading and trailing spaces from text values

for col in df_clean.select_dtypes(include="object").columns:
    df_clean[col]  = df_clean[col].str.strip()

print("Initial Processing Completed", df_clean[col])

Missing_Report = pd.DataFrame({
    "Missing_Count" : df_clean.isnull().sum(),
    "Missing_Per" : ( df_clean.isnull().sum() / len(df_clean) * 100 ).round(2)
})
print(Missing_Report)

# Check Duplicate Records
duplicate_count = df_clean.duplicated().sum()
print(duplicate_count)

df_clean = df_clean.drop_duplicates(keep="first")

print("Row After  Duplicate Removeal:", len(df_clean))
print("Remaining Duplictes:", df_clean.duplicated().sum())


print(df_clean['Category'].value_counts(dropna=False))

# Standardize Category

df_clean["Category"] = df_clean["Category"].str.title()

category_Mapping = {
   
    "Home And Kitchen": "Home & Kitchen"
}

df_clean["Category"] = df_clean["Category"].replace(category_Mapping)

print(df_clean["Category"].value_counts(dropna=False))

# Standardize Payment Method 
print(df_clean['Payment_Method'].value_counts(dropna="False"))

df_clean["Payment_Method"] = df_clean["Payment_Method"].str.title()

Payment_Mapping = {
    "Cc": "Credit Card",
    "Upi": "UPI",
    "G-Pay/Upi" : "UPI",
    "Net banking" : "Net Banking",
    "cash" : "Cash",
    "credit card" : "Credit Card",
    
}
df_clean['Payment_Method'] = df_clean['Payment_Method'].replace(Payment_Mapping)

print(df_clean['Payment_Method'].value_counts(dropna=False))

# Standardize City Names 
print(df_clean['City'].value_counts(dropna=False))

df_clean['City'] = df_clean['City'].str.strip().str.title()
City_Mapping = {
    "Nasik": "Nashik",
    "kolapur": "Kolhapur",
    "Kolapur" : "Kolhapur",
    "Thana" : "Thane",
    "Bombay": "Mumbai",
    "Nagpurr": "Nagpur",
    "Pun": "Pune",
    "Aurangbad": "Aurangabad"
}

df_clean['City'] = df_clean['City'].replace(City_Mapping)

print(df_clean['City'].value_counts(dropna=False))

# Summarizedd  Order Satatus

print(df_clean['Order_Status'].value_counts(dropna=False))

df_clean['Order_Status'] = df_clean['Order_Status'].str.strip().str.title()
Order_Mapping = {
    "DELIVERED": "Delivered",
    "Deliverd": "Delivered",
    "delivered ":"Delivered",
    "cancelled": "Cancelled",
    "return": "Returned ", 
    "Canceled":"Cancelled",
    "shipped": "Shipped",
    "Return" : "Returned"

}

df_clean['Order_Status'] = df_clean['Order_Status'].replace(Order_Mapping)

print(df_clean['Order_Status'].value_counts(dropna=False))


# Convert numeric columns
numaric_Column = [
    "Quantity",
    "Unit_Price",
    "Discount_Percent"
]

for col in numaric_Column:
    df_clean[col] = pd.to_numeric(
        df_clean[col],
        errors='coerce'
    )

print(df_clean[numaric_Column].describe())

print(df_clean.dtypes)    

# Convert Order_Date to datetime
df_clean['Order_Date'] = pd.to_datetime(
    df_clean["Order_Date"],
    format="mixed",
    dayfirst=True,
    errors='coerce'
    )
print("Order_Date Datatype:", df_clean['Order_Date'].dtypes)
print("Missing Dates:",df_clean["Order_Date"].isnull().sum())

print("Maximum Value:", df_clean['Order_Date'].max())
print("Minimum Value:", df_clean['Order_Date'].min())

print(df_clean["Order_Date"].dtype)
print(df_clean.dtypes)


# Investigate invalid and un-usual values
negative_Quantity = df_clean[df_clean['Quantity'] < 0 ]

# High Quantity
High_Quantity = df_clean[df_clean['Quantity'] > 100 ]

# Zero Prices
Zero_Prices = df_clean[df_clean['Quantity'] == 0 ]

# Invalid Discounts
Invlaid_discout = df_clean[
    (df_clean['Discount_Percent'] < 0) |
    (df_clean['Discount_Percent'] > 100)
]

print("Negative Quantity", len(negative_Quantity))
print("High Quantity", len(High_Quantity))
print("Zero Quantity", len(Zero_Prices))
print("Invalid Discount", len(Invlaid_discout))

n = negative_Quantity.head(10)
h = High_Quantity.head(10)
z = Zero_Prices.head(10)
d = Invlaid_discout.head(10)

print(n,h,z,d)

# Recheck missing values 
missing_After_Conversion = pd.DataFrame({
    "Missing_Count": df_clean.isnull().sum(),
    "Missing_Percentage": (
        df_clean.isnull().sum() / len(df_clean) * 100 ).round(2)
})  
print(missing_After_Conversion)

# Create a cleaning summary
cleanig_Summary = pd.DataFrame({
    "Metric" : [
        'Total Rows',
        'Total Columns',
        'Duplicated Rows',
        'Missing Order_Id',
        'Missing_Date',
        'Misiing_Cust_Id',
        "Missing Quantity",
        'Missing Unit_price'
    ], 

"Before Cleaning ": [
    len(df_clean),
    len(df_clean.columns),
    df_clean.duplicated().sum(),
    df_clean['Order_ID'].isnull().sum(),
    df_clean['Order_Date'].isnull().sum(),
    df_clean['Customer_ID'].isnull().sum(),
    df_clean['Quantity'].isnull().sum(),
    df_clean['Unit_Price'].isnull().sum()
],
 "After Cleaning": [
        len(df_clean),
        len(df_clean.columns),
        df_clean.duplicated().sum(),
        df_clean["Order_ID"].isnull().sum(),
        df_clean["Order_Date"].isnull().sum(),
        df_clean["Customer_ID"].isnull().sum(),
        df_clean["Quantity"].isnull().sum(),
        df_clean["Unit_Price"].isnull().sum()
    ]

})
print(cleanig_Summary)

# Final validation

print("Final Dataset Shape:", df_clean.shape)
print("\n Remaing Duplicates:")
print(df_clean.duplicated().sum())

print("\nFinal Data Types:")
print(df_clean.dtypes)

print("\nFinal Missing Values:")
print(df_clean.isnull().sum())

print("\nUnique Categories:")
print(df_clean["Category"].unique())

print("\nUnique Cities:")
print(df_clean["City"].unique())

print("\nUnique Order Status:")
print(df_clean["Order_Status"].unique())


# Check Product_Name to Product_Id Relationship 

product_id_check = (
    df_clean.dropna(subset=["Product_Name","Product_ID"]).groupby("Product_Name")
)["Product_ID"].nunique()

print("Products with multiple Product_Id Values:")
print(product_id_check[product_id_check > 1])

# Check pro_name to category Relationship 
category_Check = (
    df_clean.dropna(subset=['Product_Name', 'Category']).groupby('Product_Name')['Category'].nunique()
)

print("\n Products with multiple Category Values :")
print(category_Check[category_Check > 1])

# Check Customer_Id to city consistancy
customer_city_check =(
df_clean.dropna(subset=['Customer_ID','City']).groupby('Customer_ID')['City'].nunique())

print('\n Customer IDs with Multiple Cities :')
print(customer_city_check[customer_city_check > 1])


# After Cleaning Duplicates 
print(df_clean.duplicated().sum())
df_clean = df_clean.drop_duplicates()
print(df_clean.shape)


before = len(df_clean)
df_clean = df_clean.dropna(subset=['Order_ID', 'Product_Name','Order_Status'])
print(before, "->", len(df_clean))

repeat_ids = df_clean[df_clean.duplicated(subset=['Order_ID'], keep = False)]
print(len(repeat_ids))
print(repeat_ids.sort_values('Order_ID').head(10))

df_clean["_nulls"] =  df_clean.isna().sum(axis=1)
df_clean = (df_clean.sort_values(['Order_ID', "_nulls"])
            .drop_duplicates(subset=['Order_ID'], keep ='first')
            .drop(columns = "_nulls"))
print(df_clean['Order_ID'].is_unique)


df_clean['Payment_Method'] = df_clean['Payment_Method'].replace({"Cod": "Cash"})
print(df_clean["Payment_Method"].value_counts(dropna=False))

orig_dates = df.loc[df_clean.index, "Order_Date"]
bad_dates = orig_dates[df_clean["Order_Date"].isna() & orig_dates.notna()]
print(len(bad_dates))
print(bad_dates.value_counts().head(10))


print(df_clean['Quantity'].quantile([0.5,0.9,0.95,0.99]))
print(df_clean.groupby("Product_Name")["Unit_Price"].agg(["min","median","max"]).head(10))

print(df_clean['Product_Name'].value_counts(dropna=False))

print(df_clean["Product_Name"].nunique())

df_clean['Product_Name'] = df_clean['Product_Name'].str.replace("3","e", regex = False)

print(df_clean['Product_Name'])

print(df_clean["Product_Name"].nunique())

print(df_clean['Product_Name'].value_counts(dropna=False))

print(df_clean["Product_Name"].nunique())
print(df_clean["Product_Name"].value_counts())
print(df_clean.groupby("Product_ID")["Product_Name"].nunique().max())

price_table = df_clean.groupby('Product_Name')['Unit_Price'].agg(['min' , 'median', 'max','count'])
print(price_table)

commen_price = df_clean.groupby('Product_Name')['Unit_Price'].agg(lambda s: s.mode().iloc[0])
print(commen_price)

df_clean['Common_Price'] = df_clean['Product_Name'].map(commen_price)

off = df_clean[df_clean['Unit_Price'].notna() & (df_clean["Unit_Price"] != df_clean['Common_Price'])]
print(len(off))
print((off['Unit_Price'] / off['Common_Price']).round(2).value_counts().head(10))

print(df_clean.groupby("Product_Name")["Unit_Price"].nunique())

df_clean["Price_Was_Fixed"] = df_clean["Unit_Price"] != df_clean["Common_Price"]
print(df_clean["Price_Was_Fixed"].sum())

df_clean["Unit_Price"] = df_clean["Common_Price"]
print(df_clean["Unit_Price"].isna().sum())
print(df_clean.groupby("Product_Name")["Unit_Price"].agg(["min", "median", "max", "nunique"]))
df_clean = df_clean.drop(columns="Common_Price")
print(df_clean.shape)

print(df_clean["Quantity"].value_counts(dropna=False).sort_index())
print(df_clean["Discount_Percent"].value_counts(dropna=False).sort_index())



QTY_MAX = 5   
df_clean.loc[(df_clean["Quantity"] <= 0) | (df_clean["Quantity"] > QTY_MAX), "Quantity"] = np.nan
df_clean.loc[(df_clean["Discount_Percent"] < 0) | (df_clean["Discount_Percent"] > 100), "Discount_Percent"] = np.nan

print(df_clean[["Quantity", "Discount_Percent"]].isna().sum())

print(df_clean.groupby("Product_Name")["Category"].nunique().max())
print(df_clean.groupby("Product_Name")["Product_ID"].nunique().max())

df_clean["Category_Was_Missing"] = df_clean["Category"].isna()

cat_map = df_clean.dropna(subset=["Category"]).groupby("Product_Name")["Category"].first()
df_clean["Category"] = df_clean["Category"].fillna(df_clean["Product_Name"].map(cat_map))

id_map = df_clean.dropna(subset=["Product_ID"]).groupby("Product_Name")["Product_ID"].first()
df_clean["Product_ID"] = df_clean["Product_ID"].fillna(df_clean["Product_Name"].map(id_map))

print(df_clean[["Category", "Product_ID"]].isna().sum())

for col in ['Customer_Name', "Payment_Method", 'City']:
    df_clean[col] = df_clean[col].fillna("Unkoown")

print(df_clean[["Customer_Name", "Payment_Method", "City"]].isna().sum())    


for col in ["Customer_Name", "Payment_Method", "City"]:
    df_clean[col] = df_clean[col].replace("Unkoown", "Unknown")

df_clean["Customer_Name"] = df_clean["Customer_Name"].str.title()

print((df_clean[["Customer_Name", "Payment_Method", "City"]] == "Unkoown").sum())
print((df_clean[["Customer_Name", "Payment_Method", "City"]] == "Unknown").sum())

raw_dates = df.loc[df_clean.index, "Order_Date"].astype(str).str.strip()
hyphen_dates = raw_dates[raw_dates.str.fullmatch(r"\d{2}-\d{2}-\d{4}")]

first_part = hyphen_dates.str[:2].astype(int)
second_part = hyphen_dates.str[3:5].astype(int)

print("Hyphen dates:", len(hyphen_dates))
print("First part > 12:", (first_part > 12).sum())
print("Second part > 12:", (second_part > 12).sum())

qty_raw = pd.to_numeric(df.loc[df_clean.index, "Quantity"], errors="coerce")
print(df_clean.loc[qty_raw < 0, "Order_Status"].value_counts(dropna=False))
print(df_clean["Order_Status"].value_counts(dropna=False))

df_clean["Discount_Assumed_Zero"] = df_clean["Discount_Percent"].isna()
discount_used = df_clean["Discount_Percent"].fillna(0)

df_clean["Revenue"] = (
    df_clean["Quantity"] * df_clean["Unit_Price"] * (1 - discount_used / 100)
).round(2)

print("Revenue missing:", df_clean["Revenue"].isna().sum())
print("Discount assumed 0 in:", df_clean["Discount_Assumed_Zero"].sum(), "rows")
print("Revenue blank only where Quantity is blank:",
      (df_clean["Revenue"].isna() == df_clean["Quantity"].isna()).all())
print("Total revenue:", f"{df_clean['Revenue'].sum():,.2f}")
print(df_clean[["Quantity", "Unit_Price", "Discount_Percent", "Revenue"]].head(5))

rules = {
    "Order_ID": "Rows with no Order_ID were removed",
    "Order_Date": "Kept blank (invalid or missing). Left out of time analysis",
    "Customer_ID": "Kept blank. Left out of customer counts",
    "Customer_Name": "Filled with Unknown",
    "Product_ID": "Filled from Product_Name",
    "Product_Name": "Rows with no Product_Name were removed",
    "Category": "Filled from Product_Name",
    "Quantity": "Kept blank (missing or invalid). Revenue left blank",
    "Unit_Price": "Replaced by the standard price of the product",
    "Discount_Percent": "Kept blank. Treated as 0 only inside Revenue (see Discount_Assumed_Zero)",
    "Payment_Method": "Filled with Unknown",
    "City": "Filled with Unknown",
    "Order_Status": "Rows with no Order_Status were removed",
}

missing_rules = pd.DataFrame({
    "Column": list(rules.keys()),
    "Missing_Before": [int(df[c].isna().sum()) for c in rules],
    "Missing_After": [int(df_clean[c].isna().sum()) for c in rules],
    "Rule": list(rules.values()),
})
print(missing_rules.to_string(index=False))

q0 = pd.to_numeric(df["Quantity"], errors="coerce")
p0 = pd.to_numeric(df["Unit_Price"], errors="coerce")
d0 = pd.to_numeric(df["Discount_Percent"], errors="coerce")
rev0 = (q0 * p0 * (1 - d0 / 100)).sum()

metrics = [
    ("Total rows", len(df), len(df_clean)),
    ("Total columns", df.shape[1], df_clean.shape[1]),
    ("Exact duplicate rows", int(df.duplicated().sum()), int(df_clean.duplicated().sum())),
    ("Repeated Order_ID rows", int(df["Order_ID"].dropna().duplicated().sum()),
                               int(df_clean["Order_ID"].dropna().duplicated().sum())),
    ("Missing Order_Date", int(df["Order_Date"].isna().sum()), int(df_clean["Order_Date"].isna().sum())),
    ("Quantity not a clean number", int(q0.isna().sum()), int(df_clean["Quantity"].isna().sum())),
    ("Unit_Price not a clean number", int(p0.isna().sum()), int(df_clean["Unit_Price"].isna().sum())),
    ("Total Quantity", float(q0.sum()), float(df_clean["Quantity"].sum())),
    ("Total Revenue (rough before)", float(rev0), float(df_clean["Revenue"].sum())),
]

before_after = pd.DataFrame(metrics, columns=["Metric", "Before", "After"])
before_after["Change"] = before_after["After"] - before_after["Before"]
pd.options.display.float_format = "{:,.2f}".format
print(before_after.to_string(index=False))

