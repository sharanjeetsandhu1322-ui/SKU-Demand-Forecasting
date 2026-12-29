
import pandas as pd


def calculate_confidence_bands():
    """Calculate historical error bands and apply them to forecasts."""

    backtest = pd.read_csv("outputs/backtest.csv")
    forecast = pd.read_csv("outputs/forecast_next4w.csv")

    # Calculate relative errors from historical backtesting
    backtest["relative_error"] = (
        backtest["actual_units"] - backtest["model_forecast"]
    ) / backtest["model_forecast"]

    mu = backtest["relative_error"].mean()
    std = backtest["relative_error"].std()

    # Historical error coverage
    within_1sd = (
        (backtest["relative_error"] >= mu - std)
        & (backtest["relative_error"] <= mu + std)
    ).mean() * 100

    within_2sd = (
        (backtest["relative_error"] >= mu - 2 * std)
        & (backtest["relative_error"] <= mu + 2 * std)
    ).mean() * 100

    print("C3 - CONFIDENCE BAND RESULTS")
    print("Mean error:", round(mu, 4))
    print("Standard deviation:", round(std, 4))
    print("Within 1 SD:", round(within_1sd, 2), "%")
    print("Within 2 SD:", round(within_2sd, 2), "%")
    print("Reference coverage: 68% and 95%")

    # Apply 95% confidence bands to future forecasts
    forecast["lower_units"] = (
        forecast["forecast_units"] * (1 + mu - 1.96 * std)
    )

    forecast["upper_units"] = (
        forecast["forecast_units"] * (1 + mu + 1.96 * std)
    )

    forecast["lower_units"] = forecast["lower_units"].clip(lower=0)
    forecast["upper_units"] = forecast["upper_units"].clip(lower=0)

    forecast.to_csv(
        "outputs/forecast_next4w.csv",
        index=False
    )

    # Check historical actuals inside their calculated bands
    backtest["lower_band"] = (
        backtest["model_forecast"] * (1 + mu - 1.96 * std)
    ).clip(lower=0)

    backtest["upper_band"] = (
        backtest["model_forecast"] * (1 + mu + 1.96 * std)
    )

    inside_band = (
        (backtest["actual_units"] >= backtest["lower_band"])
        & (backtest["actual_units"] <= backtest["upper_band"])
    ).mean() * 100

    print("Historical actuals inside 95% band:",
          round(inside_band, 2), "%")

    print("Forecast file updated with lower_units and upper_units!")


if __name__ == "__main__":
    calculate_confidence_bands()

