import pandas as pd


FACTORIES = [

    "Lot's O' Nuts",
    "Wicked Choccy's",
    "Sugar Shack",
    "Secret Factory",
    "The Other Factory"
]


def recommend(
    simulator,
    product,
    region,
    ship_mode,
    sales,
    units,
    cost
):

    results = []

    for factory in FACTORIES:

        lead_time = simulator(

            product,
            region,
            ship_mode,
            sales,
            units,
            cost,
            factory
        )

        results.append({

            "Factory":factory,
            "Predicted Lead Time":lead_time
        })

    results = pd.DataFrame(results)

    results = results.sort_values(
        "Predicted Lead Time"
    )

    return results