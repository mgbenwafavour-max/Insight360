import matplotlib.pyplot as plt
import seaborn as sns

def visualization_revenue(df):
    """Create a bar chat showing company revenue.""" 
    plt.figure(figsize=(10, 6))

    bars = plt.bar(df["Name"], df["Revenue"])

    plt.title("Company Revenue Comparison", fontsize=16)
    plt.xlabel("Company", fontsize=12)
    plt.ylabel("Revenue", fontsize=12)

    # Displays revenue values above each bar
    for bar in bars:
        height = bar.get_height()
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            height,
            f"{height:,.0f}",
            ha="center",
            va= "bottom"
        )



    plt.tight_layout()
    plt.savefig("visuals/revenue_chart.png")
    plt.show()

def visualization_employees_vs_revenue(df):
    """Show how relationship between employees and revenue."""

    plt.figure(figsize=(10, 6))

    sns.scatterplot(
        data=df,
        x="Employees",
        y="Revenue",
        hue="Industry",
        s=150
    )

    plt.title("Company Revenue vs Employees")
    plt.xlabel("Number of Employees")
    plt.ylabel("Revenue")

    plt.tight_layout()
    plt.show()
