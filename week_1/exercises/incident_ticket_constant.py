""" 4. Incident Ticket Constants: Define two constants using ALL_CAPS: MAX_LOGIN_ATTEMPTS set to 5, and LOCKOUT_MINUTES set to 30. Print a message stating: "Policy: Account locks for 30 minutes after 5 failed attempts." using those constants. """

MAX_LOGIN_ATTEMPTS = 5
LOCKOUT_MINUTES = 30

print(f"Policy: Account locks for {LOCKOUT_MINUTES} minutes after {MAX_LOGIN_ATTEMPTS} failed attempts.")