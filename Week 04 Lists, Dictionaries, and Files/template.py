"""
RECORD CHECK  -  my version
===========================

Name  :Neema Umukundwa
Lane  : Cyber
Date  :19/10/2026

Run it:   python template.py

Work through the numbered sections in order. Each one tells you what it must do.
Delete these instructions as you replace them with your code.
"""

def check_record(value, limit):
    """Calculate and return difference, percent, and status for value vs. limit."""
    difference = value - limit
    percent = (value / limit) * 100

    if percent >= 100:
        status = "OVER LIMIT"
    elif percent >= 90:
        status = "WARNING"
    else:
        status = "OK"

    return difference, percent, status


def print_report(label, value, limit, difference, percent, status):
    """Print the formatted record check report."""
    print()
    print("=" * 34)
    print(f"  RECORD CHECK  -  {label}")
    print("=" * 34)
    print(f"  {'Value':<14} {value:>15.2f}")
    print(f"  {'Limit':<14} {limit:>15.2f}")
    print(f"  {'Difference':<14} {difference:>15.2f}")
    print(f"  {'Percent':<14} {percent:>14.2f}%")
    print(f"  {'Status':<14} {status:>15}")
    print("=" * 34)

records = [
    {"label": "R-001", "value": 87.0, "limit": 100.0},
    {"label": "R-002", "value": 120.0, "limit": 100.0},
    {"label": "R-003", "value": 95.0, "limit": 100.0},
    ]

for record in records:
    difference, percent, status = check_record(record["value"], record["limit"])
    print_report(
        record["label"],
        record["value"],
        record["limit"],
        difference,
        percent,
        status,
    )
# =============================================================== PROCESS + OUTPUT
# 3. Loop over records. For each one, call check_record and print_report.
#
#    Excellent : also keep a running count of how many were OVER LIMIT, and
#                print that once, after the loop ends.

# your loop goes here


# ==========================================================================
# 4. Before you finish:
#
#    [ ] Run it and check every record's numbers are correct by hand
#    [ ] If you are loading from a file, check what happens when the file
#        does not exist - write the error down
#    [ ] Check every function still does one job
