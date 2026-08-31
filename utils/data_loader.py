import pandas as pd
from pathlib import Path


DATA_FOLDER = (
    Path(__file__).parent.parent
    / "data"
    / "raw"
)


def load_crime_data():

    data_file = DATA_FOLDER / "crime_data.csv"

    df = pd.read_csv(data_file)

    return df


def load_fir_data():

    data_file = DATA_FOLDER / "fir_police_records.csv"

    return pd.read_csv(data_file)


def load_cdr_data():

    data_file = DATA_FOLDER / "cdr_records.csv"

    return pd.read_csv(data_file)


def load_financial_data():

    data_file = DATA_FOLDER / "financial_transactions.csv"

    return pd.read_csv(data_file)


def load_surveillance_data():

    data_file = DATA_FOLDER / "surveillance_reports.csv"

    return pd.read_csv(data_file)


def load_social_media_data():

    data_file = DATA_FOLDER / "social_media_intelligence.csv"

    return pd.read_csv(data_file)


def load_criminal_history_data():

    data_file = DATA_FOLDER / "criminal_history.csv"

    return pd.read_csv(data_file)


def load_all_data():

    return {

        "fir_police": load_fir_data(),

        "cdr": load_cdr_data(),

        "financial": load_financial_data(),

        "surveillance": load_surveillance_data(),

        "social_media": load_social_media_data(),

        "criminal_history": load_criminal_history_data()

    }   