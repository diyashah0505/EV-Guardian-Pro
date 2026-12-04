import pandas as pd
import numpy as np

# Reproducibility
np.random.seed(42)

# -----------------------------------------
# 1. Number of CAN/ECU records
# -----------------------------------------

n = 5000

# -----------------------------------------
# 2. Timestamp
# -----------------------------------------

timestamps = pd.date_range(
    start="2026-08-01 08:00:00",
    periods=n,
    freq="s"
)

# -----------------------------------------
# 3. Normal EV parameters
# -----------------------------------------

vehicle_speed = np.random.normal(
    loc=50,
    scale=10,
    size=n
).clip(0, 120)

battery_voltage = np.random.normal(
    loc=370,
    scale=8,
    size=n
)

battery_current = np.random.normal(
    loc=40,
    scale=8,
    size=n
)

soc = np.random.normal(
    loc=75,
    scale=10,
    size=n
).clip(0, 100)

motor_temperature = np.random.normal(
    loc=55,
    scale=8,
    size=n
).clip(20, 100)

accelerator = np.random.normal(
    loc=40,
    scale=15,
    size=n
).clip(0, 100)

brake = np.random.randint(
    0,
    2,
    size=n
)

# -----------------------------------------
# 4. ECU IDs
# -----------------------------------------

ecu_id = np.random.choice(
    [
        "ECU_MOTOR",
        "ECU_BATTERY",
        "ECU_BMS",
        "ECU_BRAKE"
    ],
    size=n
)

# -----------------------------------------
# 5. Normal CAN message frequency
# -----------------------------------------

message_frequency = np.random.normal(
    loc=100,
    scale=15,
    size=n
).clip(50, 150)

# -----------------------------------------
# 6. Initially all records are normal
# -----------------------------------------

attack_type = np.array(
    ["Normal"] * n,
    dtype=object
)

label = np.zeros(n, dtype=int)

# -----------------------------------------
# 7. Simulate DoS attack
# -----------------------------------------

dos_indices = np.random.choice(
    n,
    size=300,
    replace=False
)

message_frequency[dos_indices] = np.random.normal(
    loc=1000,
    scale=100,
    size=len(dos_indices)
)

attack_type[dos_indices] = "DoS"

label[dos_indices] = 1

# -----------------------------------------
# 8. Simulate Spoofing attack
# -----------------------------------------

remaining_indices = list(
    set(range(n)) - set(dos_indices)
)

spoof_indices = np.random.choice(
    remaining_indices,
    size=200,
    replace=False
)

vehicle_speed[spoof_indices] = np.random.uniform(
    150,
    200,
    size=len(spoof_indices)
)

attack_type[spoof_indices] = "Spoofing"

label[spoof_indices] = 1

# -----------------------------------------
# 9. Create dataframe
# -----------------------------------------

df = pd.DataFrame({

    "timestamp": timestamps,

    "vehicle_speed": vehicle_speed,

    "battery_voltage": battery_voltage,

    "battery_current": battery_current,

    "soc": soc,

    "motor_temperature": motor_temperature,

    "accelerator": accelerator,

    "brake": brake,

    "ecu_id": ecu_id,

    "message_frequency": message_frequency,

    "attack_type": attack_type,

    "label": label
})

# -----------------------------------------
# 10. Save dataset
# -----------------------------------------

output_path = "data/ev_security_dataset.csv"

df.to_csv(
    output_path,
    index=False
)

# -----------------------------------------
# 11. Display results
# -----------------------------------------

print("\n===================================")
print(" EV-GUARDIAN PRO DATA SIMULATOR")
print("===================================\n")

print("Dataset created successfully!")

print("\nDataset shape:")
print(df.shape)

print("\nAttack distribution:")
print(df["attack_type"].value_counts())

print("\nFirst 5 records:")
print(df.head())

print("\nDataset saved to:")
print(output_path)