#insights
def generate_insights(df, category_spend):
    total_spending = df['Amount'].sum()
    top_category = category_spend.idxmax()
    max_spend = category_spend.max()

    print("\n===== INSIGHTS =====")
    print(f"Total Spending: {total_spending}")
    print(f"Top Spending Category: {top_category}")
    print(f"Highest Category Spend: {max_spend}")

    # Overspending detection
    if max_spend > 50000:
        print("Warning: High spending detected in one category!")

    # Average spending
    avg_spend = df['Amount'].mean()
    print(f"Average Transaction Value: {avg_spend:.2f}")