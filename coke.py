import streamlit as st
from sklearn.tree import DecisionTreeRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

st.title("Eve's Coke Forecast")
st.write("How many Coke will we sell today? - @Black578Eve")

# X = [price, hot_weather]
X = [[300,0],[300,1],[350,0],[350,1],[400,0],[250,1],[320,0],[320,1],[380,0],[200,1],
     [310,0],[310,1],[360,0],[360,1],[390,0],[260,1],[330,0],[330,1],[370,0],[240,1]]
y = [40,70,30,55,20,85,35,65,25,95,
     38,68,28,52,22,80,33,62,27,88]

# Testing: split before training
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# Training
model = DecisionTreeRegressor(random_state=42)
model.fit(X_train, y_train)

# Metrics
pred = model.predict(X_test)
mae = mean_absolute_error(y_test, pred)
rmse = mean_squared_error(y_test, pred) ** 0.5
r2 = r2_score(y_test, pred)

col1, col2, col3 = st.columns(3)
col1.metric("MAE", f"{mae:.1f}")
col2.metric("RMSE", f"{rmse:.1f}")
col3.metric("R2", f"{r2:.2f}")

st.divider()

price = st.slider("Price of Coke (Naira)", 200, 450, 300)
hot = st.selectbox("Hot weather today?", [0, 1], format_func=lambda x: "Yes" if x == 1 else "No")

if st.button("Forecast"):
    result = model.predict([[price, hot]])[0]
    st.success(f"We will sell about {int(result)} Coke today")

if st.button("Predict"):
   if minutes == 0:
        st.error("Customer will NOT buy - 0 minutes spent")
    elif clicks == 0:
        st.error("Customer will NOT buy - 0 clicks")
    else:
        result = model.predict([[minutes, clicks]])[0]
        if result == 1:
            st.success("Customer WILL buy")
        else:
            st.error("Customer will NOT buy")