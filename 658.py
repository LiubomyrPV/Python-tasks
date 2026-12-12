def rainfall_statistics(rainfall):
    months = [
        "January", "February", "March", "April", "May", "June",
        "July", "August", "September", "October", "November", "December",
    ]
    values = [float(value) for value in rainfall]
    total = sum(values)
    average = total / len(values)
    highest_index = values.index(max(values))
    lowest_index = values.index(min(values))
    return (
        total,
        average,
        (values[highest_index], months[highest_index]),
        (values[lowest_index], months[lowest_index]),
    )

rainfall = []
while len(rainfall) < 12:
    rainfall.extend(input().split())

if len(rainfall) != 12:
    raise ValueError("Enter exactly 12 monthly rainfall values.")

print(rainfall_statistics(rainfall))
