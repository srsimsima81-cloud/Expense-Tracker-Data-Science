import pandas as pd
import matplotlib.pyplot as plt

def run_analysis(df):

    # -----------------------------
    # 1. Data Cleaning
    # -----------------------------
    df.drop_duplicates(inplace=True)
    df.dropna(inplace=True)

    df['Date'] = pd.to_datetime(df['Date'])

    # -----------------------------
    # 2. Feature Engineering
    # -----------------------------
    df['Month'] = df['Date'].dt.month
    df['Day'] = df['Date'].dt.day_name()

    # -----------------------------
    # 3. Analysis
    # -----------------------------
    category_spending = df.groupby('Category')['Amount'].sum()
    monthly_spending = df.groupby('Month')['Amount'].sum()

    # -----------------------------
    # 4. Visualization
    # -----------------------------

    # 📊 Pie Chart (Category-wise)
    plt.figure(figsize=(6, 6))
    category_spending.plot(kind='pie', autopct='%1.1f%%')
    plt.title("Category-wise Spending")
    plt.ylabel("")  # Remove unnecessary label
    plt.tight_layout()
    plt.savefig("outputs/category_pie.png")
    plt.clf()

    # 📊 Bar Chart (Category Spending)
    plt.figure(figsize=(8, 6))
    category_spending.plot(kind='bar')
    plt.title("Category Spending")
    plt.xlabel("Category")
    plt.ylabel("Total Amount")
    plt.xticks(rotation=45, ha='right')  # Fix label cutting
    plt.tight_layout()
    plt.savefig("outputs/category_bar.png")
    plt.clf()

    # 📈 Monthly Trend
    plt.figure(figsize=(8, 5))
    monthly_spending.plot(marker='o')
    plt.title("Monthly Spending Trend")
    plt.xlabel("Month")
    plt.ylabel("Total Amount")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("outputs/monthly_trend.png")
    plt.clf()

    return df