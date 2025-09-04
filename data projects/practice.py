import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("prj1.csv")
print(df.head())
print(df.isnull().sum())
category_totals = df.groupby('Category')['Amount'].sum()
print("Total spent per category")
print(category_totals)
# daily totals
daily_totals = df.groupby('Date')['Amount'].sum()
print("My daily expenditure")
print(daily_totals)
max_category = category_totals.idxmax()
print(f"\nMost expensive category is: {max_category} - {category_totals[max_category]}")

plt.figure(figsize= (8, 6))
category_totals.plot(kind = 'bar', color = 'teal')
plt.ylabel('prices ')
plt.title("testing everything")
plt.xticks(rotation= 45)
plt.tight_layout()
plt.show()

plt.figure(figsize = (6, 6))
category_totals.plot(kind = 'pie', autopct = '%1.1f%%', startangle = 140)
plt.show()