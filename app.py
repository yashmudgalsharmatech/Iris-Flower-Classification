import streamlit as st
import numpy as np
import pickle

with open('iris_model.pkl', 'rb') as f:
    model = pickle.load(f)

st.title("Iris Flower Prediction")

sepal_len = st.slider("Sepal Length", 4.0, 8.0)
sepal_wid = st.slider("Sepal Width", 2.0, 4.5)
petal_len = st.slider("Petal Length", 1.0, 7.0)
petal_wid = st.slider("Petal Width", 0.1, 2.5)

if st.button("Predict"):
    input_data = np.array([[sepal_len, sepal_wid, petal_len, petal_wid]])
    prediction = model.predict(input_data)
    
    species_map = {0: 'Iris-setosa', 1: 'Iris-versicolor', 2: 'Iris-virginica'}
    result = species_map[prediction[0]]
    
    st.success(f"Predicted Species: {result}")