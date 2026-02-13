import pandas as pd

df = pd.read_csv("Mall_Customers.csv")

print(df.head())

print(df.info())

print(df.isnull().sum())

print(df.duplicated().sum())

df.columns = df.columns.str.lower().str.strip().str.replace(" ", "_")

df.rename(columns={""
"customerid": "customer_id",
"gender": "gender",
"age": "age",
"annualincome": "annual_income",
"spendingscore": "spending_score"}, inplace=True)

df.to_csv("cleaned_mall_customers.csv", index=False)

print("Data cleaning completed and saved to cleaned_mall_customers.csv")

