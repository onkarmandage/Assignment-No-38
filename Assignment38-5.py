import pandas as pd

Data="student_performance_ml.csv"
df=pd.read_csv(Data)
print(df.groupby("FinalResult")["StudyHours"].mean())
print(df.groupby("FinalResult")["Attendance"].mean())