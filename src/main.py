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
    # Create visualizations
    print(df.columns.tolist())
    visualization_revenue(df)
    visualization_employees_vs_revenue(df)


    print("\nDATA ANALYSIS RESULTS")
    print(results)

if __name__ == "__main__":
    main()