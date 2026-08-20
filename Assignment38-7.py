import pandas as pd 
import matplotlib.pyplot as plt
def main():
    Data="student_performance_ml.csv"
    df=pd.read_csv(Data)

    pass_student=df[df["FinalResult"]==1]
    fail_student=df[df["FinalResult"]==0]

    plt.scatter(
        pass_student["StudyHours"],
        pass_student["PreviousScore"],
        label="pass"
    )

    plt.scatter(
        fail_student["StudyHours"],
        fail_student["PreviousScore"],
        label="fail"
    )
    plt.title("StudyHours vs PreviousScore")
    plt.xlabel("Study hours")
    plt.ylabel("PreviousScore")
    plt.grid(True)
    plt.legend()
    plt.show()

if __name__=="__main__":
    main()
    