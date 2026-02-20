import pandas as pd
import matplotlib.pyplot as plt

df  = pd.read_csv("data/student-mat.csv", sep=";")

#print(df.head())
#print(df.shape)
#print(df.columns)
#print(df.isnull().sum())
#print(df["G3"].describe())
df["G3"].hist()
plt.show()
#print(df.groupby("studytime")["G3"].mean())
#print(df.corr(numeric_only=True)["G3"].sort_values(ascending=False))


