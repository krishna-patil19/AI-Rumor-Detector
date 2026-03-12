import pandas as pd


def log_rumor(text, claim):

    data = {
        "input_text": [text],
        "claim": [claim]
    }

    df = pd.DataFrame(data)

    df.to_csv("data/rumors_log.csv", mode="a", header=False, index=False)