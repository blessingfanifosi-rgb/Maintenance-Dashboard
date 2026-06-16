"""
Generate Sample Maintenance Data
==================================
Creates a realistic CSV dataset of machine maintenance records
based on cashew shelling plant experience.

Run this once to create maintenance_records.csv
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta

np.random.seed(42)

machines = [
    "Sheller-01", "Sheller-02", "Sheller-03",
    "Conveyor-01", "Grader-01"
]

fault_types = [
    "Bearing failure",
    "Belt wear",
    "Motor overheating",
    "Blade misalignment",
    "Electrical fault",
    "Lubrication failure",
    "Vibration excess"
]

fault_weights = [0.25, 0.20, 0.15, 0.15, 0.10, 0.10, 0.05]

technicians = ["Blessing F.", "Emeka O.", "Chidi A.", "Fatima B."]

start_date = datetime(2024, 2, 1)
end_date   = datetime(2024, 12, 31)

records = []
current_date = start_date

while current_date <= end_date:
    # 2-5 incidents per week on average
    num_incidents = np.random.randint(1, 5)
    for _ in range(num_incidents):
        machine    = np.random.choice(machines, p=[0.30, 0.25, 0.20, 0.15, 0.10])
        fault      = np.random.choice(fault_types, p=fault_weights)
        downtime   = round(np.random.exponential(scale=4.0), 1)
        downtime   = max(0.5, min(downtime, 24.0))
        technician = np.random.choice(technicians)
        cost       = round(downtime * np.random.uniform(15, 45), 2)
        mtype      = np.random.choice(
            ["Corrective", "Preventive", "Predictive"],
            p=[0.55, 0.30, 0.15]
        )
        records.append({
            "date"           : current_date.strftime("%Y-%m-%d"),
            "machine_id"     : machine,
            "fault_type"     : fault,
            "maintenance_type": mtype,
            "downtime_hours" : downtime,
            "technician"     : technician,
            "repair_cost_gbp": cost
        })
    current_date += timedelta(days=np.random.randint(1, 4))

df = pd.DataFrame(records)
df = df.sort_values("date").reset_index(drop=True)
df.to_csv("maintenance_records.csv", index=False)

print(f"Generated {len(df)} maintenance records")
print(f"Date range: {df['date'].min()} to {df['date'].max()}")
print(f"\nSample records:")
print(df.head(5).to_string())
