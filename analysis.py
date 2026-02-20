import pandas as pd
import matplotlib.pyplot as plt

def main():
    df = pd.read_csv("data/student-mat.csv", sep=";")

    plt.figure()
    df["G3"].hist()
    plt.title("Distribution of Final Grade (G3)")
    plt.xlabel("G3")
    plt.ylabel("Count")
    plt.show()

    corr_g3 = df.corr(numeric_only=True)["G3"].sort_values(ascending=False)
    print("Top correlations with G3:")
    print(corr_g3.head(10))

if __name__ == "__main__":
    main()