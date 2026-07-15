#            The Super Store Analysis.
# Part one
# Pandas.
import pandas as pd
data = {
    "Name" : ["Alice", "Bob"],
    "Age" : [25,26]
}

df = pd.DataFrame(data)
print(df)

import pandas as pd
df = pd.read_excel(r"C:\Users\91790\Downloads\Python tutorial\Myntra Dataset.xlsx")
print(df.columns)
print(df.shape)
# print(df.head())
# print(df.tail())

import pandas as pd
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv")
print(df)

# First of all Read the CSv file.
import pandas as pd
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")

print(df)

# Display only 10 rows.
import pandas as pd
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
print(df.head(10))

# find the total number of rows and columns.
import pandas as pd
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
print(df.shape)
print(df)

# find the total number of rows only.
import pandas as pd
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
print("Total Number of Row: ",df.shape[0])

# Find the total number of Columns.
import pandas as pd
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
print("Total Number of Columns: ",df.shape[1])

# Find the Column Name from the database.
import pandas as pd
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
print(df.columns)

# Check the data types of the Data.
import pandas as pd
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
print(df.dtypes)

# Find Missing Valuses.
import pandas as pd
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
print(df.isnull)

# Count the total number of Missing values.
import pandas as pd
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
print(df.isnull().sum())

# Find the Duplicate values in Data sets.
import pandas as pd
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
print(df.duplicated().sum())

# Remove the Duplicates valuses from the data sets.
import pandas as pd
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
print(df.drop_duplicates(inplace=True))

# Display Statistical Summary.
import pandas as pd
# pd.set_option('dispaly,max_row',None)
# pd.set_option('display.max_columns',None)
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
print(df.describe())


# Round to 0 Decimal Places.
import pandas as pd
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
print(df.describe().astype(int))

# Display Statistical Summary of a Specific column.
import pandas as pd
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
print(df["Sales"].describe())


# Change the order date column into datetime format.
import pandas as pd
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
df["Order Date"] = pd.to_datetime(df["Order Date"],format="mixed").dt.strftime("%d-%m-%Y")
print(df["Order Date"])

df.to_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",index=False)


# Chnage the Ship Date column into datetime format.
import pandas as pd
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
df["Ship Date"] = pd.to_datetime(df["Ship Date"], format="mixed").dt.strftime("%d-%m-%Y")
print(df["Ship Date"])

df.to_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",index=False)

# Second Part
# Find the Total Sales.
import pandas as pd
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
print("total sales :", int(df["Sales"].sum()))

# Find the total Profit.
import pandas as pd
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
print("Total Profit :",int(df["Profit"].sum()))

# Find the total Discount.
import pandas as pd
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
print("Total Profit :",int(df["Discount"].sum()))

# Calculate the average Sales.
import pandas as pd
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
print("Average sales",int(df["Sales"].mean()))

# Find the highest sales.
import pandas as pd
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
print("Highest Sales: ",int(df["Sales"].max()))


# Find the Highest Profit.
import pandas as pd
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
print("Highest Profit: ",int(df["Profit"].max()))

# Find the highest Discount.
import pandas as pd
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
print("Highest Discount :",int(df["Discount"].max()))

# Find the lowest sales.
import pandas as pd
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
print("Lowest sales :",int(df["Sales"].min()))

print("Total Columns: ",df.columns)

# Find the lowest profit.
import pandas as pd
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
print("Lowest Profit :",int(df["Profit"].min()))

# Count Number of orders.
import pandas as pd
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
print("Total No Of Orders :",int(df["Order ID"].count()))

# Count the Unique number of orders.
import pandas as pd
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
print("Unique Orders :",int(df["Order ID"].nunique()))

# Unique Customer.
import pandas as pd
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
print("Unique Customer :",df["Customer Name"].unique())

# Show all customer name.
import pandas as pd
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
print("Total Customer :",df["Customer Name"])

# Show the all product Name.
import pandas as pd
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
print("Product Name :",df["Product Name"])

# Show all  unique Product Name.
import pandas as pd
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
print("Product Name :",df["Product Name"].unique())


# Find the top 10 most expensive products.
import pandas as pd
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
top_10 = df.sort_values(by="Sales",ascending=False).head(10)
print(top_10[["Product Name","Sales"]])


# Find the Lowest product by sales.
import pandas as pd
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
Lowest_product = df.sort_values(by="Sales",ascending=True).head(10)
print(Lowest_product[["Product Name","Sales"]])


# Find the average discount.
import pandas as pd
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
print("Average Discount :",round(df["Discount"].mean(),2))


#       -------------|| Level 03 (Grouping)||-----------------------
# Find the sale by region.
import pandas as pd
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
Region_Sales = df.groupby("Region")["Sales"].sum().sort_values(ascending=False)
print(Region_Sales)


# find the sales by segment.
import pandas as pd
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
total_sales = round(df.groupby("Segment")["Sales"].sum().sort_values(ascending=False),2)
print(total_sales)


# Find the profit by region.
import pandas as pd
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
total_profit = round(df.groupby("Region")["Profit"].sum().sort_values(ascending=False),2)
print(total_profit)

# Find the sales bu state.
import pandas as pd
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
sales_state = round(df.groupby("State")["Sales"].sum().sort_values(ascending=False),2)
print(sales_state)

# Find the profit by state.
import pandas as pd
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
profit_state = df.groupby("State")["Profit"].sum().sort_values(ascending=False)
print(profit_state)

# Find the sales by category.
import pandas as pd
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
category = df.groupby("Category")["Sales"].sum().sort_values(ascending=False).astype(int)
print(category)

# FInd the sales by sub category.
import pandas as pd
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
# print(df.columns)
Sub_Category = df.groupby("Sub-Category")["Sales"].sum().sort_values(ascending=False).astype(int)
print(Sub_Category)

# Keep Only uniue values based on Order ID Column.
import pandas as pd
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
unique_order = df.drop_duplicates(subset="Order ID")
print(unique_order)
unique_order.to_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",index=False)

# Average Sales by Category.
import pandas as pd
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
average_sales = df.groupby("Category")["Sales"].mean().astype(int)
print(average_sales)

# Find the total Quantity sold by category.
import pandas as pd
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
total_Qty = df.groupby("Category")["Quantity"].sum().sort_values(ascending=False)
print(total_Qty)

# Most Profitable Category.
import pandas as pd
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
total_profit = df.groupby("Category")["Profit"].sum().sort_values(ascending=False).astype(int)
print(total_profit)


# Least Profitable Category.
import pandas as pd
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
Least_Profit = df.groupby("Category")["Profit"].sum().sort_values(ascending=True).astype(int)
print(Least_Profit)


# --------------|| Level 04 ||-----------------.
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
Sales = df.groupby("Category")["Sales"].sum()
plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.bar(Sales.index, Sales.values)
plt.show()


# Create a Bar chart Sales by subcategory.
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
total_sales = df.groupby("Sub-Category")["Sales"].sum()
plt.title("Sales by Sub-Category")
plt.xlabel("Sub-Category")
plt.xticks(rotation = 45,fontsize = 12)
plt.ylabel("sales")
plt.bar(total_sales.index, total_sales.values, color = ["Skyblue","Coral","Blue"])
plt.show()

# State wise sales.
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
state = df.groupby("State")["Sales"].sum()
plt.title("State Wise Sales")
plt.xlabel("State")
plt.ylabel("sales")
plt.xticks(rotation = 45,fontsize = 8)
plt.bar(state.index,state.values)
plt.tight_layout()
plt.show()

# Sales By Region
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
region = df.groupby("Region")["Sales"].sum()
plt.title("Sales By Region")
plt.xlabel("Region")
plt.ylabel("Sales")
plt.xticks(rotation = 45,fontsize = 8)
plt.bar(region.index,region.values)
plt.show()

# Profit By category.
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
profit = df.groupby("Category")["Profit"].sum()
plt.title("Profit By category")
plt.ylabel("Profit")
plt.xlabel("Category")
plt.xticks(rotation = 45,fontsize = 8)
plt.bar(profit.index,profit.values)
plt.show()

# Monthly Sales.
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
df["Order Date"] = pd.to_datetime(df["Order Date"],format="mixed")
df["Month"] = df["Order Date"].dt.strftime("%b")
monthly = df.groupby("Month")["Sales"].sum()
plt.plot(monthly.index,monthly.values)
plt.title("Monthly Sales Trend",fontsize = 20,fontweight = "bold")
plt.xlabel("Month")
plt.xticks(rotation = 45,fontsize = 20,fontweight ="bold")
plt.ylabel("Sales")
plt.show()

# Extract the Month Name from the Order Date column.
import pandas as pd
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
df["Order Date"] = pd.to_datetime(df["Order Date"],format="mixed")
df["Month Name"] = df["Order Date"].dt.month_name()
df = df.sort_values(by="Order Date",key=lambda x: x.dt.month)
print(df)


# Extract the year from the Order date Column.
import pandas as pd
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
df["Order Date"] = pd.to_datetime(df["Order Date"],format="mixed")
df["Year"] = df["Order Date"].dt.year
df = df.sort_values(by="Order Date",key=lambda x: x.dt.year)
print(df)

# Extract Day from the date column.
import pandas as pd
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
df["Order date"] = pd.to_datetime(df["Order Date"],format="mixed")
df["Day"] = df["Order Date"].dt.day
# df = df.sort_values(by="Order Date",key=lambda x: x.dt.day)
print(df)

# Extract the day name from the order date coulmn.
import pandas as pd
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
df["Order Date"] = pd.to_datetime(df["Order Date"],format="mixed")
df["Day_Name"] = df["Order Date"].dt.day_name()
print(df)
df.to_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
print(df)

# Extract the Quarter from the order date column.
import pandas as pd
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
df["Order Date"] = pd.to_datetime(df["Order Date"],format="mixed")
df["Quarter"] = df["Order Date"].dt.quarter
print(df)
df.to_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1",index=False)

# Create a bar chart to show the day wise sales.
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
df["Order Date"] = pd.to_datetime(df["Order Date"],format="mixed")
df["Day_Name"] = df["Order Date"].dt.day_name()
Sale = df.groupby("Day_Name")["Sales"].sum().sort_index()
Sale = Sale.reindex([
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday"
])
plt.bar(Sale.index,Sale.values)
plt.title("Day Wise Sales")
plt.xlabel("Day Name")
plt.ylabel("Total Sales")
plt.show()

# Find the total sales by month.
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
# print(df.columns)
sale = df.groupby("Month Name")["Sales"].sum()
sale = sale.reindex([
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
])
plt.bar(sale.index,sale.values,)
plt.title("Month Wise Sales",fontsize = 15,fontweight = "bold")
plt.xlabel("Month Name")
plt.ylabel("Total Sale")
plt.show()


# Create a line chart to show the monthly sales.
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
sale = df.groupby("Month Name")["Sales"].sum().astype(int)
sale = sale.reindex([
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
])
plt.plot(sale.index,sale.values,color = "Orange",linewidth = 3)
plt.title("Monthly sales trends",color = "black",fontweight = "bold",fontsize = 20)
plt.xlabel("Month Name")
plt.ylabel("Total_Sales")
plt.show()

# Find the daily sales trends.
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
sale = df.groupby("Day_Name")["Sales"].sum().astype(int)
sale = sale.reindex([
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday"
])
plt.plot(sale.index,sale.values)
plt.title("Daily Sales Trends",fontsize = 20,fontweight = "bold")
plt.xlabel("Day Name")
plt.ylabel("Sales")
plt.show()


# Top 10 Customer by the sales.
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
sale = df.groupby("Customer Name")["Sales"].sum().astype(int).sort_values(ascending = False).head(10)
plt.figure(figsize=(12,4))
plt.bar(sale.index,sale.values)
plt.show()
print(sale)

# Find the Top 10 Customer By the profit & also create a bar chart.
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
profit = df.groupby("Customer Name")["Sales"].sum().sort_values(ascending = False).head(10).astype(int)
plt.figure(figsize = (10,8))
plt.bar(profit.index,profit.values)
plt.title("Top 10 Customer",fontweight = 'bold',fontsize = 20)
plt.xlabel("Customer Name")
plt.ylabel("Value of Profit")
plt.xticks(rotation = 45)
plt.show()

# Find the Bottom 10 Customer by the sales & also create a bar chart.
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
sale = df.groupby("Customer Name")["Sales"].sum().sort_values(ascending = False).tail(10).astype(int)
plt.figure(figsize=(8,6))
plt.bar(sale.index,sale.values)
plt.title("Bottom 10 Customer",fontweight = "bold",fontsize = 20)
plt.xlabel("Customer Name")
plt.xticks(rotation = 45)
plt.ylabel("Profit Value")
plt.show()

# Yearly sales trends.
import pandas as pd
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
df["Order Date"] = pd.to_datetime(df["Order Date"], format="mixed")
df["Year"] = df["Order Date"].dt.year
print(df)
df.to_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1",index =False)
print(df.columns)
sale = df.groupby("Year")["Sales"].sum().sort_values(ascending = False).head(10).astypes(int)
print(sale)

# Year Sales trends
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
sale = df.groupby("Year")["Sales"].sum().sort_values(ascending = False).astype(int)
plt.plot(sale.index,sale.values)
plt.title("Sales Over the Year",fontweight = "bold",fontsize = 20)
plt.xlabel("Year")
plt.xticks([2014,2015,2016,2017])
plt.ylabel("Values")
plt.show()
print(sale)

# Find the total sales & profit over the year. and also create a plot chart.
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
sale = df.groupby("Year")[["Sales" ,"Profit"]].sum().astype(int)
plt.plot(sale.index,sale["Sales"],linewidth = 3,marker = "o",label ="Sales")
plt.plot(sale.index,sale["Profit"],linewidth = 3,marker = "o",label = "Profit")
plt.legend()
plt.title("Sales Over the year",fontweight = "bold",fontsize = 20)
plt.xlabel("Year")
plt.xticks([2014,2015,2016,2017])
plt.ylabel("Data values")
plt.show()

# Find the monthly profit trends.
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
sale = df.groupby("Month Name")[["Sales","Profit"]].sum().astype(int)
sale = sale.reindex([
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    'November',
    "December"
])
plt.plot(sale.index,sale["Sales"],linewidth = 2, marker = "o",label = "Sales")
plt.plot(sale.index,sale["Profit"],linewidth = 2, marker = "o",label = 'Profit')
plt.title("Sales Over the Month",fontweight = "bold",fontsize = 20)
plt.xlabel("Month Name")
plt.ylabel("Data Values")
plt.show()


# Find the monthly sales trends.
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
sale = df.groupby("Month Name")["Sales"].sum().astype(int)
sale = sale.reindex([
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
])
plt.plot(sale.index,sale.values,linewidth = 2,marker = "o")
plt.title("Sales Over the Month",fontsize = 20,fontweight = "bold")
plt.xlabel("Month Name",labelpad= 20)
plt.ylabel("Data Values",labelpad=20)
plt.show()


# find the monthly profit trends.
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
profit = df.groupby("Month Name")["Profit"].sum().astype(int)
profit = profit.reindex([
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
])
plt.plot(profit.index,profit.values,linewidth = 2,marker = "o",label = "Profit")
plt.title("Profit Trend Over the Month",fontsize = 20,fontweight ="bold")
plt.xlabel("Month Name", labelpad=15)
plt.ylabel("Data values",labelpad=15)
plt.show()

# Find the Daily sales trend.
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
sale = df.groupby("Day_Name")["Sales"].sum().astype(int)
sale = sale.reindex([
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday"
])
plt.plot(sale.index,sale.values,linewidth = 2,marker = "o",label = "Sales")
plt.legend()
plt.title("Sales Over the Days",fontweight ="bold",fontsize = 20,)
plt.xlabel("Day Name",labelpad=15)
plt.ylabel("Data Values",labelpad=15)
plt.show()


# Find the loss making - product.
import pandas as pd
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
# print(df.columns)
product = df.groupby("Product Name")["Profit"].sum().astype(int).sort_values(ascending = True).head(10)
product = product[product<0]
print(product)

# which state has the highest profit.
import pandas as pd
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
profit = df.groupby("State")["Profit"].sum().astype(int).sort_values(ascending = False).head(5)
print(profit)

# Which Category has the highest average Discount.
import pandas as pd
df = pd.read_csv(r"C:\Users\91790\Downloads\Sample - Superstore.csv",encoding = "latin1")
discount = df.groupby("Category")["Discount"].mean().mul(100).round(2).sort_values(ascending = False).head(5).astype(str)+"%"
print(discount)


