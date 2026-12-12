import sys
from datetime import date, timedelta
def read_date(date_text):
    day, month, year = map(int, date_text.split())
    return date(year, month, day)
def print_next_day(date_text):
    next_day = read_date(date_text) + timedelta(days=1)
    print(f"{next_day.year}-{next_day.month}-{next_day.day}")
for line in sys.stdin:
    if line.strip():
        print_next_day(line)
