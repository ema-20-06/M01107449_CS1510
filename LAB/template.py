"""
RECORD CHECK  -  my version
===========================

Name  : Neema Umukundwa
Lane  :  Cyber 
Date  : 08/10/2026

Run it:   python template.py

Work through the numbered sections in order. Each one tells you what it must do.
Delete these instructions as you replace them with your code.
"""

label = input("Enter IP: ")     
first = float(input("Enter 1st number: "))   
second = float(input("Enter 2nd number: "))   


difference = first - second   
percent = (first / second) * 100     


print()
print("=" * 34)
print(f"  RECORD CHECK  -  {label}")
print("=" * 34)

print(f" {'First':<14}: {first:>10.2f}")
print(f" {'Second':<14}: {second:>10.2f}")
print(f" {'Difference':<14}: {difference:>10.2f}")
print(f" {'Percent':<14}: {percent:>10.2f} %")
print("=" * 34)

