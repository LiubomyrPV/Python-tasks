import sys
from datetime import date, timedelta
def read_date(date_text):
    day, month, year = map(int, date_text.split())
    return date(year, month, day)
def print_previous_day(date_text):
    previous_day = read_date(date_text) - timedelta(days=1)
    print(f"{previous_day.year}-{previous_day.month}-{previous_day.day}")
for line in sys.stdin:
    if line.strip():
        print_previous_day(line)
