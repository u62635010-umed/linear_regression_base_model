import streamlit as st
import pickle
import numpy as np

model = pickle.load(open("model/usa_house_price_model.pkl", "rb"))

st.title("House Price Prediction")

income = st.number_input("Avg. Area Income")
age = st.number_input("Avg. Area House Age")
rooms = st.number_input("Avg. Area Number of Rooms")
bedrooms = st.number_input("Avg. Area Number of Bedrooms")
population = st.number_input("Area Population")

if st.button("Predict"):

    data = np.array([[income, age, rooms, bedrooms, population]])

    pred = model.predict(data)

    st.success(f"Price: {pred[0]:,.2f}")