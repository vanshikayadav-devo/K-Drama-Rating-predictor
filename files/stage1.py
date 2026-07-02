import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
data=pd.read_csv("Dataset/Kdramas dataset (2021-2025).csv")
df=pd.DataFrame(data)
# print(df["genres"].value_counts().to_string())
# print(df.sort_values("rating",ascending=False))
# print(df["rating"].mean())

# plt.scatter(df["title"],df["rating"])
# plt.xlabel("title")
# plt.ylabel("Rating")
# plt.show()

print(df.head())
print(df.columns)
# print(df.sort_values(df["rating"],ascending=False))
print(df.info())
print(df.select_dtypes(include="object").columns)
print(df["startYear"].value_counts().sort_index())
print(df["genres"].value_counts().sort_index())
print(df.groupby("genres")["rating"].mean())# first it will group the rows of the kdramas with the same genre and then compare the rating ... and then make the list of the rating...and then take the mean of it...,
print(df["mainLead1"].value_counts().sort_values(ascending=False).to_string())
print(df.isnull().sum())
df_drop=df.dropna()
# df["genres"]=df["genres"].fillna(df["genres"].mode()[0])
# print(df["genres"])
print(df_drop.isnull().sum())

print(df.columns)









