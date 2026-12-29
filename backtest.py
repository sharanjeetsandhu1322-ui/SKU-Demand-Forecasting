
import pandas as pd
from forecast import baseline, festive_multipliers


def ape(actual, forecast):
    """Absolute percentage error, in percent."""
    return abs(actual - forecast) / actual * 100


def run_backtest():
    """Backtest baseline and festive forecasting models."""

    data = pd.read_csv("data/weekly_demand.csv")
    master = pd.read_csv("data/sku_master.csv")

    data = data.merge(
        master[["sku_id", "category"]],
        on="sku_id",
        how="left"
    )

    origins = [94, 113, 134]
    results = []

    for origin in origins:

        multipliers = festive_multipliers(
            pd.read_csv("data/weekly_demand.csv"),
            origin
        )

        for _, sku in master.iterrows():

            sku_id = sku["sku_id"]
            category = sku["category"]

            base = baseline(data, sku_id, origin)

            if base is None or base == 0:
                continue

            for week in range(origin + 1, origin + 5):

                actual_row = data[
                    (data["sku_id"] == sku_id)
                    & (data["week_no"] == week)
                ]

                if actual_row.empty:
                    continue

                row = actual_row.iloc[0]
                actual = row["weekly_units"]
                festival = row["festival_label"]

                multiplier = 1

                if row["is_festive_week"] == 1:
                    multiplier = multipliers.get(
                        (category, festival), 1
                    )

                model_forecast = base * multiplier

                results.append({
                    "origin": origin,
                    "sku_id": sku_id,
                    "category": category,
                    "week_no": week,
                    "actual_units": actual,
                    "baseline_forecast": base,
                    "model_forecast": model_forecast,
                    "baseline_ape": ape(actual, base),
                    "model_ape": ape(actual, model_forecast)
                })

    result = pd.DataFrame(results)

    result.to_csv(
        "outputs/backtest.csv",
        index=False
    )

    print("Backtesting completed!")
    print("Total rows:", len(result))
    print("Columns:", result.columns.tolist())
    print(result.head())


if __name__ == "__main__":
    run_backtest()
