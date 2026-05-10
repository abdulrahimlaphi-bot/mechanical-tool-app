import streamlit as st
import pandas as pd

# Set page configuration
st.set_page_config(page_title="Mechanical Unit & Density Tool", layout="centered")

# --- HEADER SECTION ---
st.title("Mechanical Unit Converter & Density Checker")
st.subheader("Developer Information")
st.markdown(f"""
**Name:** AbdulRahim  
**Roll Number:** 25-ME-199  
**Section:** C
""")
st.divider()

# --- MATERIAL DENSITY CHECKER ---
st.header("Material Density Checker")
# Data for common engineering materials
material_data = {
    "Material": ["Steel", "Aluminum", "Copper", "Cast Iron", "Titanium", "PVC", "Concrete"],
    "Density (kg/m³)": [7850, 2700, 8960, 7200, 4500, 1400, 2400],
    "Density (lb/ft³)": [490, 168.5, 559, 450, 281, 87, 150]
}
df = pd.DataFrame(material_data)

selected_material = st.selectbox("Select a Material:", df["Material"])
details = df[df["Material"] == selected_material]

col1, col2 = st.columns(2)
with col1:
    st.metric("Density (kg/m³)", details["Density (kg/m³)"].values[0])
with col2:
    st.metric("Density (lb/ft³)", details["Density (lb/ft³)"].values[0])

st.divider()

# --- MECHANICAL UNIT CONVERTER ---
st.header("Unit Converter")
conversion_type = st.radio("Choose Category:", ["Pressure", "Power", "Torque"])

if conversion_type == "Pressure":
    val = st.number_input("Value in Bar:", value=1.0)
    st.write(f"{val} Bar = **{val * 100:.2f}** kPa")
    st.write(f"{val} Bar = **{val * 14.5038:.2f}** psi")

elif conversion_type == "Power":
    val = st.number_input("Value in Kilowatts (kW):", value=1.0)
    st.write(f"{val} kW = **{val * 1.34102:.2f}** hp (Mechanical)")
    st.write(f"{val} kW = **{val * 1000:.2f}** Watts")

elif conversion_type == "Torque":
    val = st.number_input("Value in Newton-meters (N·m):", value=1.0)
    st.write(f"{val} N·m = **{val * 0.73756:.2f}** lb·ft")
