import pandas as pd 
import matplotlib.pyplot as plt

def main():
    Data="student_performance_ml.csv"
    df=pd.read_csv(Data)
    df.boxplot(column="SleepHours",by="FinalResult")
    plt.xlabel("final result (0=fail ,1=pass)")
    plt.ylabel("Sleep Hours")
    plt.title("Sleep Hours vs FinalResult")
    plt.suptitle("")
    plt.show()

if __name__=="__main__":
    main()
    