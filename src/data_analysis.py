import pandas as pd


def analyze_data(df):
    """Calculate basic statistics and performance insights from company data."""

    # Calculate basic statistics
    total_revenue = df["Revenue"].sum()
    average_revenue = df["Revenue"].mean()
    highest_revenue = df["Revenue"].max()
    average_employees = df["Employees"].mean()

    # Identify the company with the highest revenue
    top_company = df.loc[df["Revenue"].idxmax(), "Name"]
    # Rank companies by revenue
    company_ranking = df[["Name", "Revenue"]].sort_values(
        by="Revenue", ascending=False
        )

    # Calculate total revenue for each industry
    industry_revenue = df.groupby("Industry")["Revenue"].sum()

    # Identify the industry with the highest revenue
    top_industry = industry_revenue.idxmax()

    # Calculate revenue generated per employee
    revenue_per_employee = (
        df.assign(
            Revenue_Per_Employee=df["Revenue"] / df["Employees"]
        )
        .set_index("Name")["Revenue_Per_Employee"]
        .to_dict()
    )

    # Return all analysis results
    return {
        "Total Revenue": total_revenue,
        "Average Revenue": average_revenue,
        "Highest Revenue": highest_revenue,
        "Average Employees": average_employees,
        "Top Company": top_company,
        "Top Industry": top_industry,
        "Revenue Per Employee": revenue_per_employee
    }