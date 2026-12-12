def print_even_numbers(numbers):
    even_numbers = [str(number) for number in numbers if number % 2 == 0]
    print(" ".join(even_numbers))
numbers = [int(value) for value in input().split()]
print_even_numbers(numbers)
