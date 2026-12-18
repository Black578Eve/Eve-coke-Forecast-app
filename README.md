Eve-coke-Forecast-app
Coke Forecast

Forecasting project: predict how many Coke we will sell today.

My 7 Cycle
Forecasting, Classification, Clustering, Time Series, Training, Testing, Metrics

This project is Forecasting, so metrics are MAE, RMSE, R2. Not Accuracy.

Features
- Price of Coke
- Hot weather: Yes / No

Model
DecisionTreeRegressor
Training: model.fit(X_train, y_train)
Testing: train_test_split, test_size=0.3

Metrics
MAE, RMSE, R2 shown on top with st.metric and st.divider()

Run Locally
streamlit run coke_app.py

Built by @Black578Eve