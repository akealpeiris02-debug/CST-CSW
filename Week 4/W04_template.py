"""
RECORD CHECK  -  my version
===========================

Name  : Akeal Peiris
Lane  :  IT

Run it:   python template.py

Checks how full each server's disk is. Loads the servers from servers.txt
(one per line: hostname,GB used,GB total), prints a bordered report for each
one, writes hostname,status lines to server_results.txt, and finally says how
many servers were OVER LIMIT.
"""

DATA_FILE = "servers.txt"
RESULTS_FILE = "server_results.txt"

# =================================================================== FUNCTIONS

def check_record(value, limit, warning_at=90):
    """Return the free space, the percentage used and the status for one server."""
    difference = limit - value
    percent = (value / limit) * 100

    if percent >= 100:
        status = "OVER LIMIT"
    elif percent >= warning_at:
        status = "WARNING"
    else:
        status = "OK"

    return difference, percent, status


def print_report(label, value, limit, difference, percent, status):
    """Print one bordered report - shows only, calculates nothing."""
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


def load_records(path):
    """Read hostname,used,total lines from a file and return a list of dicts."""
    records = []
    with open(path) as f:
        for line in f:
            label, value, limit = line.strip().split(",")
            records.append({"label": label, "value": float(value), "limit": float(limit)})
    return records


# ====================================================================== STORE

try:
    records = load_records(DATA_FILE)
except FileNotFoundError:
    print(f"Could not find {DATA_FILE} - starting with no records.")
    records = []


# =============================================================== PROCESS + OUTPUT

over_limit_count = 0

with open(RESULTS_FILE, "w") as results:
    for record in records:
        difference, percent, status = check_record(record["value"], record["limit"])

        print_report(record["label"], record["value"], record["limit"],
                     difference, percent, status)
        results.write(f"{record['label']},{status}\n")

        if status == "OVER LIMIT":
            over_limit_count = over_limit_count + 1

print()
print(f"Servers checked    : {len(records)}")
print(f"Servers OVER LIMIT : {over_limit_count}")
print(f"Results written to : {RESULTS_FILE}")


# ==========================================================================
# Testing notes:
#
#   [x] Checked every record by hand:
#       srv-01   87 / 120  ->  33.00 free,  72.50 %, OK
#       srv-02  110 / 120  ->  10.00 free,  91.67 %, WARNING
#       srv-03  130 / 120  -> -10.00 free, 108.33 %, OVER LIMIT
#       srv-04   40 / 250  -> 210.00 free,  16.00 %, OK
#       srv-05  240 / 250  ->  10.00 free,  96.00 %, WARNING
#       Servers OVER LIMIT: 1
#
#   [x] Changed DATA_FILE to a file that does not exist. Without try/except it
#       crashed with FileNotFoundError. With try/except it prints
#       "Could not find ... - starting with no records." and carries on.
#
#   [x] Every function does one job: check_record calculates,
#       print_report prints, load_records only builds the list.
