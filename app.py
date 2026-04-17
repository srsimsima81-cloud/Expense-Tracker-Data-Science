import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/expenses.csv")

st.title("💲Expense Dashboard")

# Filter
category = st.selectbox("Select Category", df['Category'].unique())
filtered = df[df['Category'] == category]

st.write(filtered)

# Chart
category_spending = df.groupby('Category')['Amount'].sum()

fig, ax = plt.subplots()
category_spending.plot(kind='bar', ax=ax)
st.pyplot(fig)

# Total
st.metric("Total Spending", df['Amount'].sum())