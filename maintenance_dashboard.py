"""
Maintenance Data Dashboard
===========================
Reads a CSV file of machine maintenance records and produces
visual charts showing downtime trends, fault frequency, and MTBF.

Author: Blessing Fanifosi
Based on real-world maintenance experience at Robust International Commodities
"""

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import numpy as np
from datetime import datetime


# ── Load data ─────────────────────────────────────────────────────────────
def load_data(filepath="maintenance_records.csv"):
    """Load and validate maintenance records from CSV."""
    df = pd.read_csv(filepath, parse_dates=["date"])
    df["month"] = df["date"].dt.to_period("M")
    df["month_str"] = df["date"].dt.strftime("%b %Y")
    print(f"\n  Loaded {len(df)} maintenance records from {filepath}")
    print(f"  Date range: {df['date'].min().date()} to {df['date'].max().date()}")
    return df


# ── Summary statistics ─────────────────────────────────────────────────────
def print_summary(df):
    """Print key maintenance KPIs to the terminal."""
    total_downtime = df["downtime_hours"].sum()
    avg_downtime   = df["downtime_hours"].mean()
    total_records  = len(df)
    machines       = df["machine_id"].nunique()

    print("\n" + "="*55)
    print("  MAINTENANCE DASHBOARD — SUMMARY")
    print("="*55)
    print(f"  Total records         : {total_records}")
    print(f"  Machines monitored    : {machines}")
    print(f"  Total downtime        : {total_downtime:.1f} hours")
    print(f"  Avg downtime/incident : {avg_downtime:.1f} hours")
    print("-"*55)

    print("\n  Downtime by machine:")
    machine_dt = df.groupby("machine_id")["downtime_hours"].sum().sort_values(ascending=False)
    for machine, hours in machine_dt.items():
        print(f"    {machine:<20} {hours:.1f} hrs")

    print("\n  Top fault types:")
    fault_counts = df["fault_type"].value_counts()
    for fault, count in fault_counts.items():
        print(f"    {fault:<30} {count} incidents")

    print("="*55)


# ── MTBF calculation ───────────────────────────────────────────────────────
def calculate_mtbf(df):
    """
    Mean Time Between Failures per machine.
    MTBF = Total operating hours / Number of failures
    Assumes 24hr/day operation minus downtime.
    """
    date_range_days = (df["date"].max() - df["date"].min()).days + 1
    total_hours     = date_range_days * 24

    mtbf = {}
    for machine in df["machine_id"].unique():
        machine_df   = df[df["machine_id"] == machine]
        failures     = len(machine_df)
        downtime     = machine_df["downtime_hours"].sum()
        operating    = total_hours - downtime
        mtbf[machine] = operating / failures if failures > 0 else 0

    return mtbf


# ── Plotting ───────────────────────────────────────────────────────────────
def plot_dashboard(df):
    """
    Generate a 4-panel maintenance dashboard:
    1. Monthly downtime trend
    2. Downtime by machine (bar chart)
    3. Fault type frequency (pie chart)
    4. MTBF by machine (bar chart)
    """
    fig = plt.figure(figsize=(14, 10))
    fig.suptitle("Maintenance Dashboard — Cashew Shelling Plant",
                 fontsize=15, fontweight="bold", y=0.98)

    gs = gridspec.GridSpec(2, 2, figure=fig, hspace=0.4, wspace=0.35)

    colors = ["#185FA5", "#993C1D", "#2E7D32", "#F57C00", "#6A1B9A", "#00838F"]

    # ── Plot 1: Monthly downtime trend ─────────────────────────────────────
    ax1 = fig.add_subplot(gs[0, 0])
    monthly = df.groupby("month_str")["downtime_hours"].sum()
    # sort by date order
    month_order = df.sort_values("date")["month_str"].unique()
    monthly = monthly.reindex([m for m in month_order if m in monthly.index])

    ax1.plot(range(len(monthly)), monthly.values, color="#185FA5",
             linewidth=2, marker="o", markersize=5)
    ax1.fill_between(range(len(monthly)), monthly.values,
                     alpha=0.15, color="#185FA5")
    ax1.set_xticks(range(len(monthly)))
    ax1.set_xticklabels(monthly.index, rotation=45, ha="right", fontsize=8)
    ax1.set_xlabel("Month", fontsize=10)
    ax1.set_ylabel("Total Downtime (hours)", fontsize=10)
    ax1.set_title("Monthly Downtime Trend", fontsize=11, fontweight="bold")
    ax1.grid(True, alpha=0.3)

    # ── Plot 2: Downtime by machine ────────────────────────────────────────
    ax2 = fig.add_subplot(gs[0, 1])
    machine_dt = df.groupby("machine_id")["downtime_hours"].sum().sort_values(ascending=True)
    bars = ax2.barh(machine_dt.index, machine_dt.values,
                    color=colors[:len(machine_dt)], edgecolor="white")
    ax2.set_xlabel("Total Downtime (hours)", fontsize=10)
    ax2.set_title("Downtime by Machine", fontsize=11, fontweight="bold")
    ax2.grid(True, alpha=0.3, axis="x")
    for bar, val in zip(bars, machine_dt.values):
        ax2.text(val + 0.3, bar.get_y() + bar.get_height()/2,
                 f"{val:.1f}h", va="center", fontsize=8)

    # ── Plot 3: Fault type frequency ───────────────────────────────────────
    ax3 = fig.add_subplot(gs[1, 0])
    fault_counts = df["fault_type"].value_counts()
    wedges, texts, autotexts = ax3.pie(
        fault_counts.values,
        labels=fault_counts.index,
        autopct="%1.1f%%",
        colors=colors[:len(fault_counts)],
        startangle=90,
        pctdistance=0.75
    )
    for text in texts:
        text.set_fontsize(8)
    for autotext in autotexts:
        autotext.set_fontsize(8)
    ax3.set_title("Fault Type Distribution", fontsize=11, fontweight="bold")

    # ── Plot 4: MTBF by machine ────────────────────────────────────────────
    ax4 = fig.add_subplot(gs[1, 1])
    mtbf = calculate_mtbf(df)
    machines = list(mtbf.keys())
    values   = list(mtbf.values())
    bars4 = ax4.bar(machines, values, color=colors[:len(machines)],
                    edgecolor="white")
    ax4.set_xlabel("Machine", fontsize=10)
    ax4.set_ylabel("MTBF (hours)", fontsize=10)
    ax4.set_title("Mean Time Between Failures (MTBF)", fontsize=11, fontweight="bold")
    ax4.tick_params(axis="x", rotation=30)
    ax4.grid(True, alpha=0.3, axis="y")
    for bar, val in zip(bars4, values):
        ax4.text(bar.get_x() + bar.get_width()/2, val + 5,
                 f"{val:.0f}h", ha="center", fontsize=8)

    plt.savefig("maintenance_dashboard.png", dpi=150, bbox_inches="tight")
    print("\n  Dashboard saved → maintenance_dashboard.png")
    plt.show()


# ── Main ───────────────────────────────────────────────────────────────────
def main():
    print("\n" + "="*55)
    print("  MAINTENANCE DATA DASHBOARD")
    print("  Cashew Shelling Plant — Fault Analysis")
    print("="*55)

    df = load_data("maintenance_records.csv")
    print_summary(df)
    plot_dashboard(df)


if __name__ == "__main__":
    main()
