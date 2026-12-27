""" 17. Remaining Login Attempts (-): Set MAX_ATTEMPTS = 5. Ask the user how many failed login attempts have occurred so far (e.g., 3), convert it to an integer, and print how many attempts remain before lockout. """

MAX_ATTEMPTS = 5

failed_attempts = input("Enter attempt failed attempts made: ")
failed_attempts = int(failed_attempts)
attempt_remaining = MAX_ATTEMPTS - failed_attempts

print(f"There are {attempt_remaining} attempt(s) before lockout")