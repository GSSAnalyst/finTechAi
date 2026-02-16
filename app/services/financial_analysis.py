import pandas as pd

REQUIRED_COLUMNS = {"month", "revenue", "expenses"}

def analyze_financials(df: pd.DataFrame) -> dict:
    """
    Analyze monthly financial data and return insights + alerts.
    Expected columns: month, revenue, expenses
    """

    # Validate columns
    missing = REQUIRED_COLUMNS - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    df = df.copy()
    df["month"] = pd.to_datetime(df["month"])
    df = df.sort_values("month")

    # Core metrics
    df["margin"] = df["revenue"] - df["expenses"]
    df["margin_pct"] = (df["margin"] / df["revenue"]) * 100
    df["revenue_mom_pct"] = df["revenue"].pct_change() * 100
    df["expenses_mom_pct"] = df["expenses"].pct_change() * 100

    latest = df.iloc[-1]
    insights = []
    alerts = []

    insights.append(
        f"Latest month revenue is {latest['revenue']:.2f} with expenses of {latest['expenses']:.2f}."
    )
    insights.append(f"Operating margin percentage is {latest['margin_pct']:.1f}%.")
    insights.append(
        f"Operating margin for the latest month is {latest['margin']:.2f}."
    )

    if not pd.isna(latest["revenue_mom_pct"]):
        insights.append(
            f"Revenue changed by {latest['revenue_mom_pct']:.1f}% compared to the previous month."
        )

    if not pd.isna(latest["expenses_mom_pct"]):
        insights.append(
            f"Expenses changed by {latest['expenses_mom_pct']:.1f}% compared to the previous month."
        )

    # Simple risk flags
    if latest["revenue_mom_pct"] < -10:
        alerts.append("Revenue dropped more than 10% month-over-month.")

    if latest["expenses_mom_pct"] > 10:
        alerts.append("Expenses increased more than 10% month-over-month.")

    return {
        "rows_analyzed": int(df.shape[0]),
        "latest_month": str(latest["month"].date()),
        "insights": insights,
        "alerts": alerts,
    }
