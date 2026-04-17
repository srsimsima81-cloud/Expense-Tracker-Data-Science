def generate_insights(df):

    print("\n📊 INSIGHTS:")

    category_spending = df.groupby('Category')['Amount'].sum()

    # Top category
    print("\nTop Spending Category:")
    print(category_spending.idxmax())

    # Overspending detection
    threshold = df['Amount'].mean()
    overspending = category_spending[category_spending > threshold]

    print("\n⚠️ Overspending Categories:")
    print(overspending)

    # Payment behavior
    payment = df.groupby('Payment_Method')['Amount'].sum()
    print("\n💳 Payment Method Usage:")
    print(payment)

    # Spending by day
    day_spending = df.groupby('Day')['Amount'].sum().sort_values(ascending=False)
    print("\n📅 Highest Spending Day:")
    print(day_spending.head(1))