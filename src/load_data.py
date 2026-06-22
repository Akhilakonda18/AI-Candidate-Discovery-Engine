import pandas as pd

def load_candidates():

    df = pd.read_json(
        "data/candidates.jsonl",
        lines=True
    )

    return df