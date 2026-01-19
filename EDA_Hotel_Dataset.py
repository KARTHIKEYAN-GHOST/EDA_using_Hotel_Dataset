import pandas as pd
import matplotlib.pyplot as plt

df1=pd.read_csv("/content/i1.csv")
df2=pd.read_csv("/content/i2.csv")
df=df1.merge(df2,how='outer')

#BASIC EDA(Exploratory Data Analysis): SHAPE,INFO,DESCRIBE
print(df.info())
print(df.describe())

print(df.shape)

#NULL value count in each column:
print(df.isnull().sum())

#unique values in a column:
print(df["Invoice No."].unique())

#number of unique values in a column:
print(df["Invoice No."].nunique())

df['Final Total'].sum()

print(df['Final Total'].sum()/df['Invoice No.'].nunique())

#28327
inv_tot=df.groupby('Invoice No.')['Final Total'].sum()
print(inv_tot.loc[28327])

print(df.groupby('Item Name')['Qty.'].sum().sort_values(ascending=False))#[:3] for particular number of items.

gp=df.groupby('Item Name')['Qty.'].sum().sort_values(ascending=False)[:3]
gp.plot(kind="bar")
plt.show()

print(df.groupby('Item Name')['Final Total'].sum().sort_values(ascending=False))

#2023-09-14
print(df.groupby('Invoice No.')['Final Total'].sum().loc['2023-09-14'].sum())


print((df.groupby('Invoice No.')['Final Total'].sum()>df.groupby('Invoice No.')['Final Total'].sum().mean()).sum())