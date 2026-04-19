#main
import os
from src.data_generator import generate_data
from src.data_cleaning import clean_data
from src.analysis import analyze_data
from src.visualization import create_visualizations
from src.insights import generate_insights

def main():
    print("Starting Expense Tracker Project...")

    # Create folders
    os.makedirs("data", exist_ok=True)
    os.makedirs("outputs", exist_ok=True)

    # Step 1: Generate Data
    df = generate_data()
    print("Data Generated")

    # Step 2: Clean Data
    df = clean_data(df)
    print("Data Cleaned")

    # Step 3: Analysis
    category_spend, monthly_spend = analyze_data(df)
    print("Analysis Completed")

    # Step 4: Visualization
    create_visualizations(category_spend, monthly_spend)
    print("Visualizations Created")

    # Step 5: Insights
    generate_insights(df, category_spend)
    print("Insights Generated")

    print("Project Completed Successfully!")

if __name__ == "__main__":
    main()