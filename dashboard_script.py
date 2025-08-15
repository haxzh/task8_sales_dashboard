import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("Superstore_Sales.csv")
df["Month-Year"] = pd.to_datetime(df["Order Date"]).dt.strftime("%b-%Y")

# Sales over Months
sales_over_months = df.groupby("Month-Year")["Sales"].sum()
plt.figure()
sales_over_months.plot(marker='o')
plt.title("Sales Over Months")
plt.xticks(rotation=45)
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("line_sales_over_months.png")
plt.close()

# Sales by Region
sales_by_region = df.groupby("Region")["Sales"].sum()
plt.figure()
sales_by_region.plot(kind='bar')
plt.title("Sales by Region")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("bar_sales_by_region.png")
plt.close()

# Sales by Category (Donut)
sales_by_category = df.groupby("Category")["Sales"].sum()
plt.figure()
plt.pie(sales_by_category, labels=sales_by_category.index, autopct='%1.1f%%', startangle=140, wedgeprops=dict(width=0.3))
plt.title("Sales by Category")
plt.tight_layout()
plt.savefig("donut_sales_by_category.png")
plt.close()
