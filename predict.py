# predict.py
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression

# Load the dataset
df = pd.read_csv('AAPL.csv')  # Add your CSV file here
df = df[['Close']]

# Create prediction column
future_days = 25
df['Prediction'] = df[['Close']].shift(-future_days)

# Create feature dataset
X = np.array(df.drop(['Prediction'], axis=1))[:-future_days]
y = np.array(df['Prediction'])[:-future_days]

model = LinearRegression()
model.fit(X, y)

def predict_next(price):
    return model.predict(np.array([[price]]))[0]
