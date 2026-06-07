import joblib

from sklearn.model_selection import train_test_split

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

from sklearn.ensemble import (
    RandomForestRegressor
)

from preprocessing import load_data
from feature_engineering import create_features


df = load_data(
    "../data/Nassau Candy Distributor.csv"
)

X, y, encoders = create_features(df)

X_train, X_test, y_train, y_test = train_test_split(

    X,
    y,
    test_size=0.2,
    random_state=42
)

model = RandomForestRegressor(

    n_estimators=300,
    random_state=42
)

model.fit(X_train, y_train)

pred = model.predict(X_test)

print(
    "MAE:",
    mean_absolute_error(
        y_test,
        pred
    )
)

print(
    "RMSE:",
    mean_squared_error(
        y_test,
        pred
    ) ** 0.5
)

print(
    "R2:",
    r2_score(
        y_test,
        pred
    )
)

joblib.dump(
    model,
    "../models/leadtime_model.pkl"
)

joblib.dump(
    encoders,
    "../models/encoders.pkl"
)

print("Model Saved")