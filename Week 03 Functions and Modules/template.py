"""
RECORD CHECK  -  my version
===========================

Name  :Neema Umukundwa
Lane  :  Cyber
Date  :14/10/2026

Run it:   python template.py

Work through the numbered sections in order. Each one tells you what it must do.
Delete these instructions as you replace them with your code.
"""


def status_of(percent):
    if percent >= 100:
        return "OVER LIMIT"
    elif percent >= 90:
        return "WARNING"
    else:
        return "OK"

def check(value, limit):
    difference = value - limit
    percent = (value / limit) * 100
    return difference, percent

def print_report(label, value, limit, difference, percent, status):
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

    over_limit_count = 0

while True:
    label = input("Enter label (or 'quit' to stop): ")
    if label == "quit":
        break

    value = float(input("Enter value: "))
    limit = float(input("Enter limit: "))

    difference, percent = check(value, limit)
    status = status_of(percent)

    if status == "OVER LIMIT":
        over_limit_count += 1

    print_report(label, value, limit, difference, percent, status)

print()
print(f"Total OVER LIMIT records: {over_limit_count}")



# ==========================================================================
# 5. Before you finish:
#
#    [ ] Run it three times with different numbers
#    [ ] Run it with a total of 0 and note the error (do not fix it yet)
#    [ ] Check every function does one job - if a function both calculates
#        and prints, split it
