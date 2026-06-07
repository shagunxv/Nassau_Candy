from sklearn.preprocessing import LabelEncoder


def create_features(df):

    df = df.copy()

    categorical_cols = [

        "Ship Mode",
        "Region",
        "Division",
        "Factory",
        "Product Name"
    ]

    encoders = {}

    for col in categorical_cols:

        le = LabelEncoder()

        df[col] = le.fit_transform(
            df[col].astype(str)
        )

        encoders[col] = le

    X = df[

        [
            "Ship Mode",
            "Region",
            "Division",
            "Factory",
            "Product Name",
            "Sales",
            "Units",
            "Cost"
        ]
    ]

    y = df["Lead_Time"]

    return X, y, encoders