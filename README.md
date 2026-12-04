# EV-Guardian Pro
### Integrated Electric Vehicle Cybersecurity and Safety Monitoring Framework

## Project Overview

EV-Guardian Pro is an academic project focused on improving electric vehicle cybersecurity and safety through an integrated monitoring framework.

The project combines ECU intrusion detection, battery monitoring and validation, and driver monitoring into a unified architecture supported by a central Risk Fusion Engine.

## System Architecture

The framework consists of three major layers:

1. **Physical Layer:** Monitors vehicle parameters, battery-related signals and hardware inputs.
2. **Cyber Layer:** Analyzes ECU communication and detects potential cyber threats.
3. **Driver Layer:** Represents driver monitoring and safety-related analysis.

A central Risk Fusion Engine combines risk information from these layers.

## Key Features

- ECU intrusion detection
- CAN communication monitoring
- Battery parameter monitoring
- DoS attack detection
- Spoofing attack detection
- Machine learning-based classification
- Interactive Streamlit dashboard
- EV telemetry simulation

## Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Scikit-learn
- Joblib
- Arduino and CAN communication

## Project Structure

```text
EV-Guardian-Pro/
├── dashboard/
│   └── app.py
├── data/
│   └── ev_security_dataset.csv
├── hardware/
├── models/
│   ├── attack_classifier.pkl
│   ├── features.pkl
│   └── intrusion_detection_model.pkl
├── notebooks/
│   └── 01_data_exploration.ipynb
├── src/
│   └── data_simulator.py
├── .gitignore
├── README.md
└── requirements.txt
```

## Machine Learning Models

- Intrusion Detection Model: Identifies normal and potentially malicious vehicle telemetry.
- Attack Classifier: Classifies attack patterns such as DoS and Spoofing.

## Dataset

The project includes a synthetic dataset containing 5,000 records with vehicle speed, battery voltage, battery current, SOC, motor temperature, accelerator position, brake status, ECU ID and CAN message frequency.

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR-USERNAME/EV-Guardian-Pro.git
cd EV-Guardian-Pro
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the dashboard:

```bash
streamlit run dashboard/app.py
```

## Hardware Architecture

The prototype architecture involves physical ECUs communicating over CAN. Hardware signals are interfaced through Arduino-based components and transferred to a laptop for monitoring and analysis.

Note: The current repository contains the software components. Separate hardware source files are not included.

## Project Objective

To explore an integrated approach to electric vehicle cybersecurity and safety through telemetry analysis, intrusion detection and driver-aware monitoring.

**EV-Guardian Pro | Academic Project**
