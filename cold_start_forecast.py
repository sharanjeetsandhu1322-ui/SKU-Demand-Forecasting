
import pandas as pd
from math import sqrt
from forecast import festive_multipliers


def make_cold_start_forecast():
    """Forecast cold-start SKUs using limited non-festive history."""

    data = pd.read_csv("data/weekly_demand.csv")
    master = pd.read_csv("data/sku_master.csv")
    calendar = pd.read_csv("data/calendar.csv")

    multipliers = festive_multipliers(data, 144)

    data = data.merge(
        master[["sku_id", "category"]],
        on="sku_id",
        how="left"
    )

    future_calendar = (
        calendar[calendar["week_no"] > 144]
        .drop_duplicates("week_no")
        .set_index("week_no")
    )

    results = []

    for _, sku in master.iterrows():

        sku_id = sku["sku_id"]
        category = sku["category"]

        history = data[
            (data["sku_id"] == sku_id)
            & (data["week_no"] >= 133)
            & (data["week_no"] <= 144)
            & (data["is_festive_week"] == 0)
        ]

        if len(history) >= 4 or len(history) == 0:
            continue

        n = len(history)
        baseline = history["weekly_units"].mean()
        sample_sd = history["weekly_units"].std(ddof=1)

        standard_error = sample_sd / sqrt(n)

        base_lower = max(0, baseline - 1.96 * standard_error)
        base_upper = baseline + 1.96 * standard_error

        price = history["price_inr"].iloc[-1]

        for week in range(145, 149):

            week_info = future_calendar.loc[week]
            festival = week_info["festival_label"]

            if pd.isna(festival):
                festival = ""

            multiplier = 1

            if week_info["is_festive_week"] == 1:
                multiplier = multipliers.get(
                    (category, festival), 1
                )

            forecast_units = baseline * multiplier

            results.append({
                "sku_id": sku_id,
                "week_no": week,
                "festival_label": festival,
                "n_weeks": n,
                "baseline_units": baseline,
                "multiplier": multiplier,
                "forecast_units": forecast_units,
                "price_inr": price,
                "value_inr": forecast_units * price,
                "lower_units": base_lower * multiplier,
                "upper_units": base_upper * multiplier
            })

    result = pd.DataFrame(results)

    result.to_csv(
        "outputs/forecast_cold_start.csv",
        index=False
    )

    print("E3 - COLD-START FORECAST")
    print("Total rows:", len(result))
    print("Cold-start SKUs:", result["sku_id"].nunique())
    print("Columns:", result.columns.tolist())
    print(result.to_string(index=False))


def navratri_reality_check():
    """Compare cold-start forecasts with actual Navratri sales."""

    data = pd.read_csv("data/weekly_demand.csv")
    master = pd.read_csv("data/sku_master.csv")

    multipliers = festive_multipliers(data, 144)

    data = data.merge(
        master[["sku_id", "category"]],
        on="sku_id",
        how="left"
    )

    results = []

    for _, sku in master.iterrows():

        sku_id = sku["sku_id"]
        category = sku["category"]

        history = data[
            (data["sku_id"] == sku_id)
            & (data["week_no"].between(133, 144))
            & (data["is_festive_week"] == 0)
        ]

        if len(history) >= 4 or len(history) == 0:
            continue

        baseline = history["weekly_units"].mean()

        actual_rows = data[
            (data["sku_id"] == sku_id)
            & (data["week_no"].isin([143, 144]))
        ]

        for _, actual_row in actual_rows.iterrows():

            festival = actual_row["festival_label"]
            multiplier = multipliers.get(
                (category, festival), 1
            )

            predicted = baseline * multiplier
            actual = actual_row["weekly_units"]

            ape = abs(actual - predicted) / actual * 100

            results.append({
                "sku_id": sku_id,
                "week_no": actual_row["week_no"],
                "festival_label": festival,
                "actual_units": actual,
                "predicted_units": predicted,
                "ape_percent": ape
            })

    result = pd.DataFrame(results)

    result.to_csv(
        "outputs/navratri_reality_check.csv",
        index=False
    )

    print("\nE3(c) - NAVRATRI REALITY CHECK")
    print(result.to_string(index=False))
    print(
        "\nMean APE:",
        round(result["ape_percent"].mean(), 2),
        "%"
    )

if __name__ == "__main__":
    make_cold_start_forecast()
    navratri_reality_check()
