import streamlit as st
import pandas as pd
import joblib
import os

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="EV-Guardian Pro",
    page_icon="🛡️",
    layout="wide"
)

# --------------------------------------------------
# LOAD MODELS
# --------------------------------------------------

BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

MODEL_DIR = os.path.join(
    BASE_DIR,
    "models"
)

ids_model = joblib.load(
    os.path.join(
        MODEL_DIR,
        "intrusion_detection_model.pkl"
    )
)

attack_model = joblib.load(
    os.path.join(
        MODEL_DIR,
        "attack_classifier.pkl"
    )
)

features = joblib.load(
    os.path.join(
        MODEL_DIR,
        "features.pkl"
    )
)

# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.title("🛡️ EV-Guardian Pro")

st.subheader(
    "Real-Time ECU Intrusion Detection & "
    "Driver-Aware Cyber-Physical Security"
)

st.divider()

# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

st.sidebar.header("🚗 EV Parameters")

vehicle_speed = st.sidebar.slider(
    "Vehicle Speed (km/h)",
    0.0,
    200.0,
    50.0
)

battery_voltage = st.sidebar.slider(
    "Battery Voltage (V)",
    300.0,
    450.0,
    370.0
)

battery_current = st.sidebar.slider(
    "Battery Current (A)",
    0.0,
    150.0,
    40.0
)

soc = st.sidebar.slider(
    "Battery SOC (%)",
    0.0,
    100.0,
    75.0
)

motor_temperature = st.sidebar.slider(
    "Motor Temperature (°C)",
    20.0,
    120.0,
    55.0
)

accelerator = st.sidebar.slider(
    "Accelerator (%)",
    0.0,
    100.0,
    40.0
)

brake = st.sidebar.selectbox(
    "Brake Status",
    [0, 1],
    format_func=lambda x:
        "Pressed" if x == 1 else "Released"
)

message_frequency = st.sidebar.slider(
    "CAN Message Frequency",
    50.0,
    1500.0,
    100.0
)

# --------------------------------------------------
# CREATE INPUT DATA
# --------------------------------------------------

input_data = pd.DataFrame([{
    "vehicle_speed": vehicle_speed,
    "battery_voltage": battery_voltage,
    "battery_current": battery_current,
    "soc": soc,
    "motor_temperature": motor_temperature,
    "accelerator": accelerator,
    "brake": brake,
    "message_frequency": message_frequency
}])

# Ensure exact feature order
input_data = input_data[features]

# --------------------------------------------------
# PREDICTION
# --------------------------------------------------

binary_prediction = ids_model.predict(
    input_data
)[0]

attack_prediction = attack_model.predict(
    input_data
)[0]

attack_probabilities = attack_model.predict_proba(
    input_data
)[0]

confidence = max(
    attack_probabilities
) * 100

# --------------------------------------------------
# SYSTEM STATUS
# --------------------------------------------------

st.header("🔐 Security Status")

if binary_prediction == 0:

    st.success(
        "🟢 SYSTEM NORMAL"
    )

    st.write(
        "No significant intrusion pattern detected."
    )

else:

    st.error(
        "🔴 INTRUSION DETECTED"
    )

    st.write(
        f"**Attack Type:** {attack_prediction}"
    )

    st.write(
        f"**Confidence:** {confidence:.2f}%"
    )

    if attack_prediction == "DoS":
        risk = "HIGH"
    elif attack_prediction == "Spoofing":
        risk = "HIGH"
    else:
        risk = "MEDIUM"

    st.write(
        f"**Risk Level:** {risk}"
    )

st.divider()

# --------------------------------------------------
# VEHICLE KPIs
# --------------------------------------------------

st.header("🚗 Vehicle Telemetry")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Vehicle Speed",
        f"{vehicle_speed:.1f} km/h"
    )

with col2:
    st.metric(
        "Battery SOC",
        f"{soc:.1f}%"
    )

with col3:
    st.metric(
        "Battery Voltage",
        f"{battery_voltage:.1f} V"
    )

with col4:
    st.metric(
        "CAN Frequency",
        f"{message_frequency:.0f} msg/s"
    )

# --------------------------------------------------
# SECURITY DETAILS
# --------------------------------------------------

st.divider()

st.header("📡 ECU / CAN Security Analysis")

col1, col2 = st.columns(2)

with col1:

    st.write("### Current Input")

    st.dataframe(
        input_data,
        use_container_width=True
    )

with col2:

    st.write("### Detection Result")

    result = pd.DataFrame({
        "Parameter": [
            "IDS Result",
            "Attack Type",
            "Confidence"
        ],
        "Value": [
            "Normal"
            if binary_prediction == 0
            else "Attack",
            attack_prediction,
            f"{confidence:.2f}%"
        ]
    })

    st.dataframe(
        result,
        use_container_width=True
    )

# --------------------------------------------------
# EXPLANATION
# --------------------------------------------------

st.divider()

st.header("🧠 System Interpretation")

if binary_prediction == 0:

    st.info(
        "The current EV telemetry resembles normal "
        "operating behavior."
    )

elif attack_prediction == "DoS":

    st.warning(
        "The system detected an unusually high CAN "
        "message frequency, which is consistent with "
        "a potential Denial-of-Service / CAN flooding attack."
    )

elif attack_prediction == "Spoofing":

    st.warning(
        "The system detected abnormal vehicle-speed "
        "behavior consistent with a potential ECU "
        "spoofing attack."
    )