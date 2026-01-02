import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("sales_data.csv")
df['Revenue'] = df['Quantity'] * df['Price']
df['Profit'] = df['Revenue'] - (df['Quantity'] * df['Cost'])

print("Total Revenue:", df['Revenue'].sum())

region_sales = df.groupby('Region')['Revenue'].sum()
region_sales.plot(kind='bar', title='Sales by Region')
plt.show()
