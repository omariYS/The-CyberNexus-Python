""" 22. Live Port Scan Status (end): Simulate a clean terminal status update using two separate print() statements. The first should output "[*] Checking SSH port 22 on target ... " without moving to a new line (end=""), and the second should immediately print "[OPEN]" on the exact same line. """

print("[*] Checking SSH port 22 on target ... ", end="")
print("[OPEN]")