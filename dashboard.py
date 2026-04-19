#dashboard
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from datetime import date

file_path = "data/expenses.csv"

# -----------------------------
# Load Data
# -----------------------------
try:
    df = pd.read_csv(file_path)
except:
    df = pd.DataFrame(columns=["Date", "Category", "Amount", "Payment_Method"])

# Fix Date column
df['Date'] = pd.to_datetime(df['Date'], errors='coerce')

# Remove invalid rows (fix None issue)
df = df.dropna(subset=['Date', 'Amount', 'Category'])

# -----------------------------
# Title
# -----------------------------
st.title("Expense Tracker")

# -----------------------------
# ADD EXPENSE
# -----------------------------
st.subheader("Add Expense")

with st.form("expense_form"):
    col1, col2 = st.columns(2)

    with col1:
        expense_date = st.date_input("Date", value=date.today())
        category = st.selectbox("Category", ["Food", "Rent", "Travel", "Shopping", "Utilities", "Entertainment"])

    with col2:
        amount = st.number_input("Amount (₹)", min_value=1)
        payment = st.selectbox("Payment Method", ["Cash", "UPI", "Card"])

    submitted = st.form_submit_button("Add")

    if submitted:
        new_row = pd.DataFrame({
            "Date": [pd.to_datetime(expense_date)],
            "Category": [category],
            "Amount": [amount],
            "Payment_Method": [payment]
        })

        df = pd.concat([df, new_row], ignore_index=True)

        df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
        df = df.dropna(subset=['Date'])

        df.to_csv(file_path, index=False)

        st.success("Expense added")

# -----------------------------
# FILTER
# -----------------------------
st.subheader("Filter")

category_filter = st.multiselect(
    "Category",
    options=sorted(df['Category'].unique()),
    default=sorted(df['Category'].unique())
)

filtered_df = df[df['Category'].isin(category_filter)].copy()

# Format Date (REMOVE TIME)
filtered_df['Date'] = filtered_df['Date'].dt.date

# -----------------------------
# DISPLAY DATA
# -----------------------------
st.subheader("Expense Data")
st.dataframe(filtered_df)

# -----------------------------
# ANALYSIS
# -----------------------------
if not filtered_df.empty:

    category_spend = filtered_df.groupby('Category')['Amount'].sum()
    monthly_spend = filtered_df.groupby(pd.to_datetime(filtered_df['Date']).dt.month)['Amount'].sum()

    col1, col2 = st.columns(2)

    # Pie Chart
    with col1:
        st.subheader("Category Distribution")
        fig1, ax1 = plt.subplots()
        ax1.pie(category_spend, labels=category_spend.index, autopct='%1.1f%%')
        st.pyplot(fig1)

    # Line Chart
    with col2:
        st.subheader("Monthly Trend")
        fig2, ax2 = plt.subplots()
        ax2.plot(monthly_spend.index, monthly_spend.values, marker='o')
        ax2.set_xlabel("Month")
        ax2.set_ylabel("Amount (₹)")
        st.pyplot(fig2)

    # -----------------------------
    # INSIGHTS
    # -----------------------------
    st.subheader("Insights")

    total = filtered_df['Amount'].sum()
    top_category = category_spend.idxmax()

    st.write("Total Spending: ₹", total)
    st.write("Top Category:", top_category)

else:
    st.write("No data available")