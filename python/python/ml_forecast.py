# ML + Time-series forecasting starter for diphtheria
# Goal: Forecast next 4 weeks of cases, compare with SEIR model
# Replace dummy data with NCDC weekly data

import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error

# Example: weekly cases - replace with real NCDC data
# columns: week, cases
data = pd.DataFrame({
    'week': range(1, 51),
    'cases': [5, 8, 12, 20, 35, 40, 38, 30, 25, 20] * 5
})

# Create lag features for time-series forecasting
for lag in [1, 2, 3, 4]:
    data[f'lag_{lag}'] = data['cases'].shift(lag)

data = data.dropna()
X = data[['lag_1', 'lag_2', 'lag_3', 'lag_4']]
y = data['cases']

# Train / test split: last 8 weeks as test
X_train, X_test = X[:-8], X[-8:]
y_train, y_test = y[:-8], y[-8:]

model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

pred = model.predict(X_test)
print("MAE:", mean_absolute_error(y_test, pred))
print("Predictions for last 8 weeks:", pred)

# Next step: Compare MAE with SEIR model
# Next step: Try ARIMA, Prophet, XGBoost, LSTM
