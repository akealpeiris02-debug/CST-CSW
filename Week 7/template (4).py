"""
RECORD CHECK  -  my version
===========================

Name  :  Akeal Peiris
Lane  :  IT

Run it:   python template.py

Cleans and checks messy server records. Reads raw lines from servers_raw.txt
(spacing and capital letters all over the place), turns each one into a clean
dict, prints it with a status, and finishes with a one-line summary.
"""

DATA_FILE = "servers_raw.txt"

# =================================================================== FUNCTIONS

def parse_line(raw_line):
    """Clean one raw 'hostname, used=..., total=...' line and return it as a dict."""
    line = raw_line.strip().lower()
    hostname_part, rest = line.split(",", 1)

    record = {"hostname": hostname_part.strip()}
    for piece in rest.split(","):
        key, value = piece.split("=")
        record[key.strip()] = float(value.strip())
    return record


def status_of(record):
    """Return OVER LIMIT (100%+), WARNING (90%+) or OK for one parsed record."""
    percent = (record["used"] / record["total"]) * 100
    if percent >= 100:
        return "OVER LIMIT"
    elif percent >= 90:
        return "WARNING"
    else:
        return "OK"


def load_raw_lines(path):
    """Return every non-blank line from a file, exactly as written (not cleaned)."""
    raw_lines = []
    with open(path) as f:
        for line in f:
            if line.strip() != "":
                raw_lines.append(line)
    return raw_lines


# ====================================================================== INPUT

raw_records = load_raw_lines(DATA_FILE)


# =============================================================== PROCESS + OUTPUT

flagged = 0

for raw_record in raw_records:
    record = parse_line(raw_record)
    status = status_of(record)

    if status != "OK":
        flagged = flagged + 1

    print(f"{status:<10}  {record}")

print()
print(f"{len(raw_records)} records checked, {flagged} flagged (WARNING or OVER LIMIT)")


# ==========================================================================
# Testing notes:
#
#   [x] servers_raw.txt has 6 genuinely messy lines: extra spaces before and
#       after, spaces around "=", and mixed case (SRV, USED, Total...).
#
#   [x] Checked one by hand: "   srv-03 ,used = 130,  total=120   " becomes
#       {'hostname': 'srv-03', 'used': 130.0, 'total': 120.0}
#       130 / 120 * 100 = 108.3 %, so OVER LIMIT - matches the output.
#
#   [x] Tried a value that will not convert: "srv-07,used=unknown,total=100"
#       gave  ValueError: could not convert string to float: 'unknown'
#
#   [x] Every function does one job, with a docstring: parse_line cleans,
#       status_of decides, load_raw_lines reads the file.
