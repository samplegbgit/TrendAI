import pandas as pd
import os
from datetime import datetime

FILE = "trends.csv"

def init_file():
    if not os.path.exists(FILE):
        df = pd.DataFrame(columns=["Date","Value"])
        df.to_csv(FILE,index=False)

def add_value(value):

    init_file()

    df = pd.read_csv(FILE)

    today = datetime.now().strftime("%Y-%m-%d")

    new = {
        "Date":today,
        "Value":value
    }

    df = pd.concat([df,pd.DataFrame([new])],ignore_index=True)
    df.to_csv(FILE,index=False)