import pandas as pd 

Data="student_performance_ml.csv"
df=pd.read_csv(Data)
result_count=df["FinalResult"].value_counts()
print("FinalResult Distribution")
print(result_count)
percentage=df["FinalResult"].value_counts(normalize=True)*100
print("percentage of student is")
print(percentage)
print("percentage of pass student :",percentage.get(1),"%")
print("percentage of failed student :",percentage.get(0),"%")