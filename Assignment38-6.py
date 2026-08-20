import pandas as pd 
import matplotlib.pyplot as plt
Data="student_performance_ml.csv"
df=pd.read_csv(Data)

plt.hist(
    df["StudyHours"],
    bins=8,
    edgecolor="black",
    alpha=0.8,
    rwidth=0.9
)
plt.title("Distribution of studyhours")
plt.xlabel("Study Hours")
plt.ylabel("number of student")
plt.show()