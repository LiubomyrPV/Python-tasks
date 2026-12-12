def is_even(number):
    return number % 2 == 0
while True:
    try:
        values = input().split()
    except EOFError:
        break
    if not values:
        break
    for value in values:
        print(is_even(int(value)))