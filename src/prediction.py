from sklearn.linear_model import LinearRegression
import numpy as np
import pandas as pd

def predict_future(df):

    df['Date'] = pd.to_datetime(df['Date'])
    df['Month'] = df['Date'].dt.month

    monthly = df.groupby('Month')['Amount'].sum().reset_index()

    X = monthly['Month'].values.reshape(-1,1)
    y = monthly['Amount'].values

    model = LinearRegression()
    model.fit(X, y)

    next_month = np.array([[4]])
    prediction = model.predict(next_month)

    print(f"\n📈 Predicted Spending Next Month: {prediction[0]:.2f}")
