import pandas as pd

def analyze_data(df):

    """Calculate basic statistics from company data."""

    total_revenue = df["Revenue"].sum()
    average_revenue = df["Revenue"].mean()
    highest_revenue = df["Revenue"].max()
    average_employees = df["Employees"].mean()

    return {
        "Total Revenue": total_revenue,
        "Average Revenue": average_revenue,
        "Highest Revenue": highest_revenue,
        "Average Employees": average_employees
    }