import pandas as pd


def baseline(data, sku_id, origin):
    """
    Calculate the mean non-festive weekly demand for the
    12 weeks before the given origin.
    A minimum of 4 observations is required.
    """

    history = data[
        (data["sku_id"] == sku_id)
        & (data["week_no"] < origin)
        & (data["week_no"] >= origin - 12)
        & (data["is_festive_week"] == 0)
    ]

    if len(history) < 4:
        return None

    return history["weekly_units"].mean()


def festive_multipliers(data, origin):
    """
    Calculate category-festival multipliers using historical
    festive weeks up to the origin. Each festive observation
    uses its own preceding 12-week non-festive baseline.
    """

    master = pd.read_csv("data/sku_master.csv")

    data = data.merge(
        master[["sku_id", "category"]],
        on="sku_id",
        how="left"
    )

    data = data[data["week_no"] <= origin]

    results = {}

    festive_data = data[data["is_festive_week"] == 1]

    for (category, festival), group in festive_data.groupby(
        ["category", "festival_label"]
    ):

        ratios = []

        for _, row in group.iterrows():
            base = baseline(data, row["sku_id"], row["week_no"])

            if base is None or base == 0:
                continue

            ratios.append(row["weekly_units"] / base)

        if ratios:
            results[(category, festival)] = sum(ratios) / len(ratios)

    return results


def make_forecast(origin=144):
    """
    Generate four-week SKU-level forecasts using the R2 baseline,
    R4 festive multipliers and R5 forecast formula.
    """

    data = pd.read_csv("data/weekly_demand.csv")
    master = pd.read_csv("data/sku_master.csv")
    calendar = pd.read_csv("data/calendar.csv")

    multipliers = festive_multipliers(data, origin)

    future_calendar = (
        calendar[calendar["week_no"] > origin][
            ["week_no", "week_start", "festival_label", "is_festive_week"]
        ]
        .drop_duplicates("week_no")
        .set_index("week_no")
    )

    forecasts = []
    cold_start_skus = []

    for _, sku in master.iterrows():

        sku_id = sku["sku_id"]
        category = sku["category"]

        base = baseline(data, sku_id, origin)

        if base is None:
            cold_start_skus.append(sku_id)
            continue

        price = data.loc[
            data["sku_id"] == sku_id, "price_inr"
        ].iloc[0]

        for week in range(origin + 1, origin + 5):

            week_info = future_calendar.loc[week]

            festival = week_info["festival_label"]
            if pd.isna(festival):
                festival = ""

            multiplier = 1.0

            if week_info["is_festive_week"] == 1:
                multiplier = multipliers.get(
                    (category, festival), 1.0
                )

            forecast_units = base * multiplier
            value_inr = forecast_units * price

            forecasts.append({
                "sku_id": sku_id,
                "category": category,
                "week_no": week,
                "week_start": week_info["week_start"],
                "festival_label": festival,
                "baseline_units": base,
                "multiplier": multiplier,
                "forecast_units": forecast_units,
                "price_inr": price,
                "value_inr": value_inr
            })

    result = pd.DataFrame(forecasts)

    result.to_csv(
        "outputs/forecast_next4w.csv",
        index=False
    )

    print("B1 - B2 FORECAST RESULTS")
    print("Total forecast rows:", len(result))
    print("Cold-start SKUs left out:", cold_start_skus)

    print("\nWeekly cluster forecast:")
    print(
        result.groupby("week_no").agg(
            cluster_units=("forecast_units", "sum"),
            cluster_value_inr=("value_inr", "sum")
        ).round(2)
    )


if __name__ == "__main__":
    make_forecast()