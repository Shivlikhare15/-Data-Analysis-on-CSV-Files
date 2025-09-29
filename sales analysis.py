#!/usr/bin/env python
# coding: utf-8

# In[11]:


import pandas as pd
import matplotlib.pyplot as plt

# 1. Load CSV file
df = pd.read_csv(r"D:\sales_data_sample.csv", encoding='latin1')

# 2. Group by a column (example: 'ProductLine') and sum sales
grouped_data = df.groupby("PRODUCTLINE")["SALES"].sum()

# 3. Plot the results
grouped_data.plot(kind="bar", figsize=(8, 5), title="Total Sales by Product Line")
plt.ylabel("Total Sales")
plt.xlabel("Product Line")
plt.show()

# Print basic data insights
print("Basic Info:")
print(df.info())
print("\nSummary Statistics:")
print(df.describe())
print("\nGrouped Sales Data:")
print(grouped_data)


# In[ ]:




