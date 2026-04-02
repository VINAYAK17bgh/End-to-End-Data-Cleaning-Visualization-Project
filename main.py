# we have to design the data cleaning though pandas
# so we have to avoid these things missing values,duplicate,wrong format,outlier,incorrect data
import pandas as pd
df=pd.read_csv("file.csv")
# df.head()
# df.head()       # first 5 rows
# df.info()       # structure of data
# df.describe()   # statistics
#print(df.isnull().sum())
df.columns.str.strip()
df.dropna(subset=['CustomerID'],inplace=True)

print(df.info)
df.fillna({
    'Discount_pct': 0,
    'Coupon_Code': "No Coupon"
}, inplace=True)
print(df.isnull().sum())
df['Location']=df['Location'].str.lower()
df['Location']=df['Location'].str.strip()
df.to_csv("cleaned_data.csv",index=False)