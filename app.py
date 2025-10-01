import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("Supply Chain Analytics Dashboard")
st.write("Analyze shipment delays and driver errors by route")

# --- Sample Data ---
data = {
    "ShipmentID": [101, 102, 103, 104, 105, 106],
    "Route": ["Dallas-Houston", "Dallas-Houston", "Dallas-Austin", 
              "Dallas-Austin", "Dallas-Houston", "Dallas-Austin"],
    "DriverError": [0, 1, 0, 1, 0, 0],
    "DelayHours": [0.5, 2.0, 0.0, 3.0, 1.0, 0.5],
    "Cost": [500, 700, 400, 600, 550, 450]
}
df = pd.DataFrame(data)

# --- User Input ---
route_choice = st.selectbox("Choose a route:", df["Route"].unique())

# --- Filter Data ---
filtered = df[df["Route"] == route_choice]

# --- Show Stats ---
st.write("### Route Stats")
st.write(f"Average Delay: {filtered['DelayHours'].mean():.2f} hrs")
st.write(f"Driver Error Rate: {filtered['DriverError'].mean():.2%}")

# --- Chart ---
fig, ax = plt.subplots()
filtered["DelayHours"].plot(kind="bar", ax=ax, title=f"Delays for {route_choice}")
st.pyplot(fig)

# --- Show Raw Data ---
if st.checkbox("Show Raw Data"):
    st.write(filtered)
