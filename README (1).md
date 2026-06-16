# Maintenance Data Dashboard

A Python data analysis tool that reads machine maintenance records from a CSV file and produces a **4-panel visual dashboard** showing key maintenance KPIs for a cashew shelling plant.

Built using real-world maintenance knowledge from experience as a Maintenance Engineer at Robust International Commodities, Nigeria.

---

## What it does

- Loads maintenance records from a CSV file
- Calculates key KPIs: total downtime, average downtime per incident, MTBF
- Produces a 4-panel dashboard showing:
  1. **Monthly downtime trend** — spot seasonal patterns
  2. **Downtime by machine** — identify worst performers
  3. **Fault type distribution** — understand most common failures
  4. **MTBF by machine** — measure reliability per machine

---

## Dashboard preview

The dashboard looks like this when run:

```
=======================================================
  MAINTENANCE DASHBOARD — SUMMARY
=======================================================
  Total records         : 312
  Machines monitored    : 5
  Total downtime        : 1,247.3 hours
  Avg downtime/incident : 4.0 hours
-------------------------------------------------------
  Downtime by machine:
    Sheller-01           387.2 hrs
    Sheller-02           312.4 hrs
    ...
=======================================================
```

---

## How to run

**1. Clone the repository**
```bash
git clone https://github.com/blessingfanifosi-rgb/maintenance-dashboard.git
cd maintenance-dashboard
```

**2. Install dependencies**
```bash
pip install -r requirements.txt
```

**3. Generate sample data first**
```bash
python generate_sample_data.py
```

**4. Run the dashboard**
```bash
python maintenance_dashboard.py
```

---

## Files

| File | Description |
|------|-------------|
| `maintenance_dashboard.py` | Main dashboard script |
| `generate_sample_data.py` | Creates realistic sample CSV data |
| `maintenance_records.csv` | Generated maintenance dataset |
| `requirements.txt` | Python dependencies |

---

## Skills demonstrated

- Data loading and manipulation with **Pandas**
- Multi-panel data visualisation with **Matplotlib**
- KPI calculation: downtime analysis, MTBF, fault frequency
- Real-world domain knowledge in industrial maintenance engineering
- Clean modular Python code with docstrings

---

## Background

The dataset simulates maintenance records from a cashew shelling plant, modelled on real fault types encountered during hands-on maintenance work — bearing failures, belt wear, motor overheating, blade misalignment, and electrical faults.

MTBF (Mean Time Between Failures) is calculated as:
```
MTBF = Total operating hours / Number of failures
```
