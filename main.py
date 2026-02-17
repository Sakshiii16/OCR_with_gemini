import streamlit as st 

st.title("Coffee Shop")
st.subheader(" Welcome to our shop")

coffee= st.selectbox("Your Favourite coffee ", [" Latte", "Americano", "Espresso", "cappaccino", "Matcha"])
st.write("Your Choice is Great! ummm ", coffee, "niceeee!")

st.success("Your coffee is brewed!")