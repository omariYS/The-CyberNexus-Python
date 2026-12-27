""" 15. 4-Digit PIN Brute-Force Keyspace (**): A legacy router uses a numeric PIN. Ask the user for the PIN length (e.g., 4 or 6), convert it to an integer, and calculate the total possible combinations using 10 ** pin_length. Print the total combinations. """

pin_length = input("Enter your PIN length: ")
pin_length = int(pin_length)

total_pin_combinations = 10 ** pin_length

print(f"You PIN of {pin_length} characters has {total_pin_combinations} total possible combinations")