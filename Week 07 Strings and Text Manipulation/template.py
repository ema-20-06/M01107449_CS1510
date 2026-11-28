"""
RECORD CHECK  -  my version
===========================

Name  :Neema Umukundwa
Lane  :  Cyber
Date  :

Run it:   python template.py

Work through the numbered sections in order. Each one tells you what it must do.
Delete these instructions as you replace them with your code.
"""


def parse_line(raw_line):
    record = {}
    for piece in raw_line.strip().split(","):
        key, value = piece.split("=")
        clean_key = key.strip().lower()
        clean_value =value.strip()

        if clean_key == "attempts":
            record[clean_key] = int(clean_value)
        else:
            record[clean_key] = clean_value.lower()
    return record

def status_of(record):
    if record["attempts"] >= 5 and record["result"] == "failed":
        return "FLAGGED"
    return "OK"

messy_records = [
    "SRC=10.0.0.5,ATTEMPTS=12,RESULT=FAILED",
    " src = 10.0.0.8 , attempts = 1 , result = success ",
    "Src=20.0.6.9, Attempts=8, Result=Failed",
    " SRC=20.0.8.5 , ATTEMPTS=2 , RESULT=failed ",
    "src=77.7.2.0, attempts = 9 , result = FAILED "
]

for messy_record in messy_records:
    record = parse_line(messy_record)
    status = status_of(record)
    print(record, status)

