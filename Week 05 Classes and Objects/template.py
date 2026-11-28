"""
RECORD CHECK  -  my version
===========================

Name  :Neema Umukundwa
Lane  : Cyber 
Date  :

Run it:   python template.py

Work through the numbered sections in order. Each one tells you what it must do.
Delete these instructions as you replace them with your code.
"""


class Record:
    over_limit_count = 0

    def __init__(self, label, value, limit):
        """Initialize the record's label, value, and limit attributes."""
        self.label = label
        self.value = value
        self.limit = limit


    def status(self):
        """Return 'OVER LIMIT' (100%+), 'WARNING' (90%+), or 'OK'."""
        percent = (self.value / self.limit) * 100
        if percent >= 100:
            return "OVER LIMIT"
        elif percent >= 90:
            return "WARNING"
        else:
            return "OK"

def load_records(path):
    """Read label,value,limit lines from path and return a list of Record objects."""
    loaded = []
    with open(path) as f:
        for line in f:
            if line.strip():
                label, value, limit = line.strip().split(",")
                loaded.append(Record(label, float(value), float(limit)))
    return loaded


with open("records.txt", "w") as f:
    f.write("R-001,87,100\n")
    f.write("R-002,120,100\n")
    f.write("R-003,95,100\n")

records = load_records("records.txt")

over_limit_count = 0

for record in records:
    current_status = record.status()
    if current_status == "OVER LIMIT":
        over_limit_count += 1
    
    print()
    print("=" * 34)
    print(f"  RECORD CHECK  -  {record.label}")
    print("=" * 34)
    print(f"  {'Value':<14} {record.value:>15.2f}")
    print(f"  {'Limit':<14} {record.limit:>15.2f}")
    print(f"  {'Status':<14} {current_status:>15}")
    print("=" * 34)
    print()
    print(f"Total OVER LIMIT records: {over_limit_count}")
