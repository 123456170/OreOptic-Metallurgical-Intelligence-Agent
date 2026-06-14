import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="OreOptic - Metallurgical AI", layout="wide")

st.title("🧠 OreOptic: Metallurgical Intelligence Agent")
st.write("Optimizing recovery, reagents, and circuit performance in real time.")

# -----------------------------
# INPUT SECTION
# -----------------------------
st.header("📥 Process Inputs")

col1, col2, col3 = st.columns(3)

with col1:
    feed_rate = st.number_input("Feed Rate (t/h)", value=1000.0)
    feed_grade = st.number_input("Feed Grade (%)", value=1.2)
    p80 = st.number_input("P80 (µm)", value=150.0)

with col2:
    conc_grade = st.number_input("Concentrate Grade (%)", value=25.0)
    tail_grade = st.number_input("Tailings Grade (%)", value=0.2)
    recovery_input = st.number_input("Reported Recovery (%)", value=85.0)

with col3:
    collector = st.number_input("Collector Dosing (g/t)", value=50.0)
    frother = st.number_input("Frother Dosing (g/t)", value=30.0)
    modifier = st.number_input("Modifier Dosing (g/t)", value=20.0)

metal_price = st.number_input("Metal Price (USD/tonne)", value=8000.0)

# -----------------------------
# CALCULATIONS
# -----------------------------
st.header("📊 Performance Analysis")

# Mass balance recovery
recovery_calc = (feed_grade - tail_grade) / feed_grade * 100

# Concentration ratio
if tail_grade > 0:
    upgrade_ratio = conc_grade / feed_grade
else:
    upgrade_ratio = np.nan

# Separation efficiency (simplified Fuerstenau proxy)
separation_eff = recovery_calc * (conc_grade / (conc_grade + tail_grade))

st.metric("Calculated Recovery (%)", f"{recovery_calc:.2f}")
st.metric("Grade-Recovery Reported (%)", f"{recovery_input:.2f}")
st.metric("Separation Efficiency Index", f"{separation_eff:.2f}")

# -----------------------------
# CIRCUIT DIAGNOSIS
# -----------------------------
st.header("⚙️ Circuit Diagnosis")

issues = []

if p80 > 165:
    issues.append("⚠️ Grinding inefficiency: P80 too coarse → liberation issue likely")
elif p80 < 120:
    issues.append("⚠️ Overgrinding detected → energy waste + slime generation")

if recovery_calc < recovery_input - 3:
    issues.append("⚠️ Recovery mismatch suggests flotation or sampling loss")

if collector > 70:
    issues.append("⚠️ Collector overdosing (cost inefficiency)")
elif collector < 30:
    issues.append("⚠️ Collector underdosing (recovery loss risk)")

if frother < 20:
    issues.append("⚠️ Frother underdosing → poor bubble stability")

if len(issues) == 0:
    st.success("Circuit operating within expected metallurgical envelope")
else:
    for i in issues:
        st.warning(i)

# -----------------------------
# ECONOMICS
# -----------------------------
st.header("💰 Economic Impact")

metal_produced = feed_rate * (recovery_calc / 100) * (feed_grade / 100)
revenue = metal_produced * metal_price

loss_if_1pct = (feed_rate * 0.01 * feed_grade / 100) * metal_price * 24

st.metric("Estimated Metal Output (t/h)", f"{metal_produced:.3f}")
st.metric("Hourly Revenue (USD)", f"{revenue:,.2f}")
st.metric("Value of 1% Recovery Gain (USD/day)", f"{loss_if_1pct:,.2f}")

# -----------------------------
# VISUAL SUMMARY
# -----------------------------
st.header("📉 Grade vs Recovery Snapshot")

chart_data = pd.DataFrame({
    "Metric": ["Feed Grade", "Concentrate Grade", "Tailings Grade"],
    "Value": [feed_grade, conc_grade, tail_grade]
})

st.bar_chart(chart_data.set_index("Metric"))

# -----------------------------
# REPORT
# -----------------------------
st.header("📄 Metallurgical Summary Report")

st.write(f"""
- Feed Rate: {feed_rate} t/h  
- Feed Grade: {feed_grade}%  
- Recovery (calc): {recovery_calc:.2f}%  
- Reported Recovery: {recovery_input:.2f}%  
- Separation Efficiency: {separation_eff:.2f}  
- Estimated Revenue: ${revenue:,.2f}/h  

### Key Insight:
{"Circuit underperforming relative to reported recovery." if recovery_calc < recovery_input else "Circuit performing consistently with mass balance."}
""")