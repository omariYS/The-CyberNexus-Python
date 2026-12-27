""" 20. Caesar Cipher Index Wrap (%): In a classic Caesar cipher, letters are represented by numbers 0 to 25 (A=0, Z=25). Ask the user for a starting letter number (e.g., 24 for Y) and a shift key (e.g., 5). Calculate (letter_num + shift) % 26 to find the new wrapped letter index and print it. """

starting_letter_number = input("Enter a starting letter number (1 - 25, A = 0, Z = 25): ")
starting_letter_number = int(starting_letter_number)

shift_key = input("Enter shift key: ")
shift_key = int(shift_key)

wrapped_letter = (starting_letter_number + shift_key) % 26

print(f"The new wrapped letter number is: {wrapped_letter}")
