""" 24. Brute-Force Threshold Evaluator (>= and ==): Set LOCKOUT_THRESHOLD = 5. Ask the user to input the current number of failed login attempts, convert it to an integer, and store two Boolean variables:
        • is_locked: evaluates to True if failed attempts are greater than or equal to LOCKOUT_THRESHOLD.
        • is_exact_limit: evaluates to True if failed attempts are equal to LOCKOUT_THRESHOLD.
    Print both Boolean results with clear labels. """

LOCKOUT_THRESHOLD = 5
failed_login_attempt = input("Enter total failed login attempts: ")
failed_login_attempt = int(failed_login_attempt)

is_locked = failed_login_attempt >= LOCKOUT_THRESHOLD
is_exact_limit = failed_login_attempt == LOCKOUT_THRESHOLD

print(f"Is attempts greater than threshold: {is_locked}")
print(f"Full Attempt Status: {is_exact_limit}")