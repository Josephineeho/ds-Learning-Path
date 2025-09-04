import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("prj1.csv")# load CSV file

# df['Date'] = pd.to_datetime(df['Date'])

# df['Amount'] = pd.to_numeric(df['Amount'], errors= 'coerce')

print(df.head())# view the first few rows

print(df.isnull().sum())  #checks for missing values

category_totals = df.groupby('Category')['Amount'].sum() #total spent per category

print("Total spent per category: ")
print(category_totals)

daily_totals = df.groupby('Date')['Amount'].sum() # Daily total spending

print("\n Total spent each day: ")
print(daily_totals)

max_category = category_totals.idxmax()
print(f"\n Most expensive category: {max_category} - {category_totals[max_category]} FCFA")

# visualize spending per category
plt.figure(figsize= (8, 6))
category_totals.plot(kind = 'bar', color = 'teal')
plt.title("Total spending by category ")
plt.ylabel('Amount (FCFA)')
plt.xlabel("Category")
plt.xticks(rotation = 45)
plt.tight_layout()
plt.show()

# pie charts for spending share
plt.figure(figsize = (6, 6))
category_totals.plot(kind = 'pie', autopct = '%1.1f%%', startangle = 140)
plt.title("Spending Distribution")
plt.ylabel('')
plt.show()

