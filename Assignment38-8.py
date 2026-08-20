import pandas as pd 
import matplotlib.pyplot as plt 

def main():
    Data="student_performance_ml.csv"
    df=pd.read_csv(Data)

    plt.boxplot(
        df["Attendance"]
    )

    plt.ylabel("Attendance")
    plt.title("Boxplot of Attendance")
    plt.legend()
    plt.grid(True)
    plt.show()

if __name__=="__main__":
    main()