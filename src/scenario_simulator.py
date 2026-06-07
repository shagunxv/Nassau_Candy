import pandas as pd
import joblib


model = joblib.load(
    "models/leadtime_model.pkl"
)

encoders = joblib.load(
    "models/encoders.pkl"
)


def simulate(
    product,
    region,
    ship_mode,
    sales,
    units,
    cost,
    factory
):

    row = pd.DataFrame({

        "Ship Mode":[ship_mode],
        "Region":[region],
        "Division":["Chocolate"],
        "Factory":[factory],
        "Product Name":[product],
        "Sales":[sales],
        "Units":[units],
        "Cost":[cost]
    })

    for col in encoders:

        row[col] = encoders[col].transform(
            row[col]
        )

    prediction = model.predict(row)

    return prediction[0]