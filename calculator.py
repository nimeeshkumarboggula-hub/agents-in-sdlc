def divide(a, b):
    return a / b


def calculate_average(numbers):
    if not numbers:
        raise ValueError("numbers must not be empty")
    return sum(numbers) / len(numbers)


def is_adult(age):
    return age >= 18


def calculate_discount(price, discount):
    return price - discount


print(divide(10, 2))
