import pandas as pd

from src.product_factory_mapping import PRODUCT_FACTORY


def load_data(filepath):

    df = pd.read_csv(filepath)

    df["Order Date"] = pd.to_datetime(
        df["Order Date"],
        format="%d-%m-%Y"
    )

    df["Ship Date"] = pd.to_datetime(
        df["Ship Date"],
        format="%d-%m-%Y"
    )

    df["Lead_Time"] = (
        df["Ship Date"] -
        df["Order Date"]
    ).dt.days

    df["Factory"] = (
        df["Product Name"]
        .map(PRODUCT_FACTORY)
    )

    return df