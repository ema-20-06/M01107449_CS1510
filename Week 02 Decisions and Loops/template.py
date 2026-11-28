"""
RECORD CHECK  -  my version
===========================

Name  : Neema Umukundwa
Lane  :  Cyber
Date  : 11/10/2026

Run it:   python template.py

Work through the numbered sections in order. Each one tells you what it must do.
Delete these instructions as you replace them with your code.
"""


label = input("Enter an IP: ")     
value = float(input("Enter value: "))   
limit = float(input("Enter limit: "))  

difference = value - limit  
percent = (value / limit) * 100    


if percent >= 100:
    status = "OVER LIMIT"
elif percent >= 90:
    status = "WARNING"
else:
    status = "OK"   # replace with your if / else (or if / elif / else)

print()
print("=" * 34)
print(f"  RECORD CHECK  -  {label}")
print("=" * 34)

print(f"  {'Value':<14} {value:>15.2f}")
print(f"  {'Limit':<14} {limit:>15.2f}")
print(f"  {'Difference':<14} {difference:>15.2f}")
print(f"  {'Percent':<14} {percent:>14.2f}%")
print(f"  {'Status' :<14} {status:>15}")

print("=" * 34)

