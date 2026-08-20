import pandas as pd

Data="student_performance_ml.csv"
df=pd.read_csv(Data)
print("Data load successfully")
print("Total number of student is :",len(df))
print("count of pass student is :")
print((df["FinalResult"]==1).sum())
print("count of failed student is :")
print((df["FinalResult"]==0).sum())