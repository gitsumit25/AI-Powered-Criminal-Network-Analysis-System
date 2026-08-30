import pandas as pd
from pathlib import Path


def load_crime_data():

    data_file = (
        Path(__file__).parent.parent
        / "data"
        / "raw"
        / "crime_data.csv"
    )

    df = pd.read_csv(data_file)

    return df