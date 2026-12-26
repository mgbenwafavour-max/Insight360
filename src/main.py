from data_loader import load_data
from data_cleaning import clean_data
from data_analysis import analyze_data
from data_visualization import visualization_revenue,visualization_employees_vs_revenue


def main():
    file_path = "data/sample.csv"

    # Load the dataset
    df = load_data(file_path)

    # Clean the dataset
    df = clean_data(df)
    print("Columns after cleaning:", df.columns.tolist())
    print(df.head())

    # Analyse the dataset
    results = analyze_data(df)

    print("\n" + "=" * 50)
    print("           INSIGHT360")
    print("      BUSINESS PERFORMANCE REPORT")
    print("=" * 50)

    for metric, value in results.items():

        if metric == "Revenue Per Employee":
            print(f"\n{metric}:")
            print("-" * 30)

            for company, revenue, in value.items():
                print(f"{company:<15} {revenue:,.2f}")

        elif isinstance(value, (int, float)):
            print(f"{metric:<25} {value:,.2f}")

        else:
            print(f"{metric:<25} {value}")

    print("=" * 50)                    
          
    
    # Create visualizations
    visualization_revenue(df)
    visualization_employees_vs_revenue(df)

if __name__ == "__main__":
    main()