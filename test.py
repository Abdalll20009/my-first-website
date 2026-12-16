import random

def get_random_numbers(max_num, amount):
    """Returnera en lista med 'amount' slumpade heltal mellan 0 och max_num."""
    random_numbers = []
    num = 0
    while num < amount:
        random_numbers.append(random.randint(0, max_num))
        num += 1
    return random_numbers

# Testanrop
my_number = 10
print("Test 1: get_random_numbers(5, 3) =", get_random_numbers(5, 3))
print("Test 2: my_number =", my_number)
