#analysis
def analyze_data(df):
    # Feature Engineering
    df['Month'] = df['Date'].dt.month
    df['Year'] = df['Date'].dt.year

    # Category-wise spending
    category_spend = df.groupby('Category')['Amount'].sum()

    # Monthly spending
    monthly_spend = df.groupby('Month')['Amount'].sum()

    return category_spend, monthly_spend