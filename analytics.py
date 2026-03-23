import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

FILE = "trends.csv"

def trend_graph():

    df = pd.read_csv(FILE)

    df["Day"] = range(1,len(df)+1)

    plt.plot(df["Day"],df["Value"])

    plt.title("Trend Growth")

    plt.show()


def predict_next():

    df = pd.read_csv(FILE)

    if len(df) < 2:
        print("Not enough data")
        return

    df["Day"] = range(1,len(df)+1)

    X = df[["Day"]]
    y = df["Value"]

    model = LinearRegression()
    model.fit(X,y)

    next_day = [[len(df)+1]]

    pred = model.predict(next_day)

    print("Predicted Next Value:", round(pred[0],2))


def growth_check():

    df = pd.read_csv(FILE)

    if df["Value"].iloc[-1] > df["Value"].iloc[0]:
        print(" Upward Trend")
    else:
        print(" Downward Trend")