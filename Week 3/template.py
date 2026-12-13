"""
RECORD CHECK  -  my version
===========================

Name  :  Akeal Peiris
Lane  :  IT

Run it:   python template.py

Checks how full a server's disk is. Asks for a hostname, the GB used and the
GB total, then prints a bordered report with the free space, the percentage
used and a status. Checks as many servers as you like - type "quit" as the
hostname to stop. At the end it says how many were OVER LIMIT.
"""

# =================================================================== FUNCTIONS

def status_of(percent):
    """Return OVER LIMIT (100%+), WARNING (90%+) or OK for a percentage."""
    if percent >= 100:
        return "OVER LIMIT"
    elif percent >= 90:
        return "WARNING"
    else:
        return "OK"


def check(value, limit):
    """Return the free space and the percentage used - calculates only, prints nothing."""
    difference = limit - value
    percent = (value / limit) * 100
    return difference, percent


def print_report(label, value, limit, difference, percent, status):
    """Print one bordered report for a server - shows only, calculates nothing."""
    print()
    print("=" * 34)
    print(f"  RECORD CHECK  -  {label}")
    print("=" * 34)
    print(f"  Used        : {value:>10.2f}")
    print(f"  Total       : {limit:>10.2f}")
    print(f"  Free        : {difference:>10.2f}")
    print(f"  Percent     : {percent:>10.2f} %")
    print(f"  Status      : {status:>10}")
    print("=" * 34)
    print()


# ===================================================================== MAIN

over_limit_count = 0

while True:
    # INPUT
    label = input("Hostname (or 'quit') : ")
    if label == "quit":
        break
    value = float(input("GB used              : "))
    limit = float(input("GB total             : "))

    # PROCESS
    difference, percent = check(value, limit)
    status = status_of(percent)

    if status == "OVER LIMIT":
        over_limit_count = over_limit_count + 1

    # OUTPUT
    print_report(label, value, limit, difference, percent, status)

print(f"Servers OVER LIMIT: {over_limit_count}")


# ==========================================================================
# Testing notes:
#
#   [x] Ran it with srv-01 / 87 / 120   -> 72.50 %, OK
#       Ran it with srv-02 / 110 / 120  -> 91.67 %, WARNING
#       Ran it with srv-03 / 130 / 120  -> 108.33 %, OVER LIMIT, -10.00 free
#       Count at the end: Servers OVER LIMIT: 1
#
#   [x] Ran it with a total of 0. The error was:
#       ZeroDivisionError: float division by zero
#       It happens in check(), on the line that works out the percentage,
#       because you cannot divide by 0. (Not fixed yet, as instructed.)
#
#   [x] Every function does one job: status_of decides, check calculates,
#       print_report prints.
