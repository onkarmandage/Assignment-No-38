import pandas as pd 

Data ="student_performance_ml.csv"
df=pd.read_csv(Data)

print("Data load successfully")
print("Initial entry of the dataset are:")
print(df.head())
print("last 5 entry of the dataset are")
print(df.tail())
print("total number of row and column is ",df.shape)
print("Column name =",list(df.columns))
print("type of each column is :")
print(df.dtypes)