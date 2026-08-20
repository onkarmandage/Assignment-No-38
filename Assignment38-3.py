import pandas as pd

Data="student_performance_ml.csv"
df=pd.read_csv(Data)
print("average studyhours is :",(df["StudyHours"]).mean())
print("average Attendance is :",(df["Attendance"]).mean())
print("maximum PreviousScore is :",(df["PreviousScore"]).max())
print("minimum SleepHours is :",(df["SleepHours"]).min())