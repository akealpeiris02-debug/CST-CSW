"""
RECORD CHECK  -  my version
===========================

Name  :  Akeal Peiris
Lane  :  IT

Run it:   python template.py

Checks how full each server's disk is, using pandas. Reads servers.csv,
adds percent and status columns, shows the servers that need attention,
counts servers per status, saves the full table to servers_report.csv and
saves a bar chart of the counts to status_chart.png.
"""

import pandas as pd
import matplotlib.pyplot as plt

DATA_FILE = "servers.csv"
REPORT_FILE = "servers_report.csv"
CHART_FILE = "status_chart.png"

# ==================================================================== LOAD

df = pd.read_csv(DATA_FILE)


# ================================================================= PROCESS

df["percent"] = (df["used_gb"] / df["total_gb"]) * 100

df["status"] = df["percent"].apply(
    lambda p: "OVER LIMIT" if p >= 100 else ("WARNING" if p >= 90 else "OK")
)


# ================================================================== OUTPUT

print("ALL SERVERS")
print(df.round(2))
print()

print("NEEDS ATTENTION (not OK)")
print(df[df["status"] != "OK"].round(2))
print()

counts = df.groupby("status")["hostname"].count()
print("SERVERS PER STATUS")
print(counts)

df.to_csv(REPORT_FILE, index=False)

counts.plot(kind="bar")
plt.title("Servers per status")
plt.xlabel("Status")
plt.ylabel("Number of servers")
plt.tight_layout()
plt.savefig(CHART_FILE)

print()
print(f"Saved {REPORT_FILE} and {CHART_FILE}")


# ==========================================================================
# Testing notes:
#
#   [x] Checked one row by hand: srv-02 is 110 / 120 * 100 = 91.67 %,
#       which is 90 or more but under 100, so WARNING - matches the table.
#
#   [x] Column names match the CSV header exactly: hostname, used_gb, total_gb.
#
#   [x] No "and"/"or" in any filter, no loops, and the lambda is one expression.
