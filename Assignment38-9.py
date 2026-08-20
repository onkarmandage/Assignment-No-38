import pandas as pd 
import matplotlib.pyplot as plt

def main():
    Data="student_performance_ml.csv"
    df=pd.read_csv(Data)
    df["Result"]=df["FinalResult"].map({1:"pass",0:"fail"})

    df.boxplot(column="AssignmentsCompleted" ,by="Result")
    plt.xlabel("final result")
    plt.ylabel("Assignment completed")
    plt.title("Assignment completed vs final result")
    plt.suptitle("")
    plt.show()

if __name__=="__main__":
    main()