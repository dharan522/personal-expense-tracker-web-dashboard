
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

st.set_page_config(page_title="Personal Expense Tracker", layout="wide")

st.title("💰 Personal Expense Tracker with Data Visualization")

DATA_PATH = Path("data/expenses.csv")

# Load Data
df = pd.read_csv(DATA_PATH)

# Data Cleaning
df['Date'] = pd.to_datetime(df['Date'])
df.dropna(inplace=True)
df.drop_duplicates(inplace=True)

# Feature Engineering
df['Month'] = df['Date'].dt.strftime('%Y-%m')

st.subheader("📂 Expense Dataset Preview")
st.dataframe(df.head(10))

# KPIs
total_spending = df['Amount'].sum()
average_spending = df['Amount'].mean()
highest_category = df.groupby('Category')['Amount'].sum().idxmax()

col1, col2, col3 = st.columns(3)

col1.metric("Total Spending", f"₹{total_spending:,.0f}")
col2.metric("Average Expense", f"₹{average_spending:,.2f}")
col3.metric("Highest Category", highest_category)

# Category Analysis
st.subheader("📊 Category-wise Spending")

category_analysis = df.groupby('Category')['Amount'].sum().sort_values(ascending=False)

fig1, ax1 = plt.subplots(figsize=(8,5))
sns.barplot(x=category_analysis.index, y=category_analysis.values, ax=ax1)
ax1.set_xlabel("Category")
ax1.set_ylabel("Amount")
ax1.set_title("Category-wise Spending")
plt.xticks(rotation=30)

st.pyplot(fig1)

# Monthly Trend
st.subheader("📈 Monthly Spending Trend")

monthly_analysis = df.groupby('Month')['Amount'].sum()

fig2, ax2 = plt.subplots(figsize=(8,5))
ax2.plot(monthly_analysis.index, monthly_analysis.values, marker='o')
ax2.set_xlabel("Month")
ax2.set_ylabel("Amount")
ax2.set_title("Monthly Expense Trend")
plt.xticks(rotation=45)

st.pyplot(fig2)

# Payment Method Analysis
st.subheader("💳 Payment Method Distribution")

payment_analysis = df.groupby('Payment_Method')['Amount'].sum()

fig3, ax3 = plt.subplots(figsize=(6,6))
ax3.pie(payment_analysis.values,
        labels=payment_analysis.index,
        autopct='%1.1f%%')
ax3.set_title("Payment Method Usage")

st.pyplot(fig3)

# Daily Spending Trend
st.subheader("📅 Daily Spending Trend")

daily_spending = df.groupby('Date')['Amount'].sum()

fig4, ax4 = plt.subplots(figsize=(10,5))
ax4.plot(daily_spending.index, daily_spending.values)
ax4.set_xlabel("Date")
ax4.set_ylabel("Amount")
ax4.set_title("Daily Spending")

st.pyplot(fig4)

# Report Generation
st.subheader("📄 Financial Summary")

report_df = pd.DataFrame({
    'Metric': [
        'Total Spending',
        'Average Expense',
        'Highest Spending Category'
    ],
    'Value': [
        total_spending,
        average_spending,
        highest_category
    ]
})

st.dataframe(report_df)

report_df.to_csv("reports/expense_summary_report.csv", index=False)

st.success("✅ Report Generated Successfully")
