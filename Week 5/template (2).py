"""
RECORD CHECK  -  my version
===========================

Name  :  Akeal Peiris
Lane  :  IT

Run it:   python template.py

Checks how full each server's disk is, using a Record class. Loads the servers
from servers.txt (one per line: hostname,GB used,GB total) as Record objects,
prints a bordered report for each one, and says how many were OVER LIMIT.
"""

DATA_FILE = "servers.txt"

# ====================================================================== CLASS

class Record:
    """One server: its hostname, GB used and GB total."""

    over_limit_count = 0    # class-level: one running total shared by every Record

    def __init__(self, label, value, limit):
        """Store the hostname, GB used and GB total on the new object."""
        self.label = label
        self.value = value
        self.limit = limit

    def free(self):
        """Return how many GB are still free."""
        return self.limit - self.value

    def percent(self):
        """Return the GB used as a percentage of the GB total."""
        return (self.value / self.limit) * 100

    def status(self):
        """Return OVER LIMIT (100%+), WARNING (90%+) or OK."""
        p = self.percent()
        if p >= 100:
            return "OVER LIMIT"
        elif p >= 90:
            return "WARNING"
        else:
            return "OK"


# ==================================================================== RECORDS

def load_records(path):
    """Read hostname,used,total lines from a file and return a list of Record objects."""
    records = []
    with open(path) as f:
        for line in f:
            label, value, limit = line.strip().split(",")
            records.append(Record(label, float(value), float(limit)))
    return records


records = load_records(DATA_FILE)


# ==================================================================== OUTPUT

for record in records:
    status = record.status()        # called once, stored, then reused below

    if status == "OVER LIMIT":
        Record.over_limit_count = Record.over_limit_count + 1

    print()
    print("=" * 34)
    print(f"  RECORD CHECK  -  {record.label}")
    print("=" * 34)
    print(f"  Used        : {record.value:>10.2f}")
    print(f"  Total       : {record.limit:>10.2f}")
    print(f"  Free        : {record.free():>10.2f}")
    print(f"  Percent     : {record.percent():>10.2f} %")
    print(f"  Status      : {status:>10}")
    print("=" * 34)

print()
print(f"Servers checked    : {len(records)}")
print(f"Servers OVER LIMIT : {Record.over_limit_count}")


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
#   [x] Objects are independent: made r1 = Record("srv-01", 87, 120) and
#       r2 = Record("srv-02", 110, 120), changed r1.value to 50 and printed
#       both - r1.value was 50, r2.value was still 110.
#
#   [x] Every method only reads its own object (self), and every method and
#       __init__ has a one-line docstring.
