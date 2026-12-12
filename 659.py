from datetime import date
def is_valid_date(day, month, year):
    try:
        date(year, month, day)
        return True
    except ValueError:
        return False
date_parts = []
while True:
    try:
        values = input().split()
    except EOFError:
        break
    if not values:
        break
    date_parts.extend(int(value) for value in values)
    while len(date_parts) >= 3:
        day, month, year = date_parts[:3]
        del date_parts[:3]
        print(is_valid_date(day, month, year))

