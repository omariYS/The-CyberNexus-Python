# Python Exercises

```markdown
1. Exercises
    Part 1: Variables, Naming Conventions & Data Types

    Focus: Proper snake_case naming, ALL_CAPS constants, and identifying str, int, float, and bool.
    1. Fix the Broken Malware Analyst Script: Rewrite the following invalid variable names so they follow Python rules and cybersecurity snake_case best practices:
        • 1st_attacker_ip = "185.220.101.4"
        • target-port = 445
        • is firewall active = False
        • max retries = 3 (Make this a proper constant)
    2. Threat Intelligence Profile: Create four variables to store details about a newly discovered ransomware strain: its name ("LockBit"), the port it exploits (3389), its CVSS severity score (9.8), and whether a patch is available (False). Print all four variables on separate lines.
    3. Data Type Auditor: Write a script with these four variables: ip = "10.0.0.5", port = 80, latency = 12.4, and is_encrypted = True. Use Python's built-in type() function inside print() statements to verify and display the exact data type of each variable.
    4. Incident Ticket Constants: Define two constants using ALL_CAPS: MAX_LOGIN_ATTEMPTS set to 5, and LOCKOUT_MINUTES set to 30. Print a message stating: "Policy: Account locks for 30 minutes after 5 failed attempts." using those constants.
    5. String vs. Integer Trap: Create two variables: port_a = "80" and port_b = 80. Print the result of port_a + port_a and compare it to the result of port_b + port_b. Add a comment (#) explaining why the outputs are different.

    Part 2: input() and print() (Exercises 6–9)

    Focus: Capturing operator input and formatting clean terminal banners and alerts.
    6. Reconnaissance Banner: Ask the user to input a target_domain (e.g., "example.com"). Print a formatted terminal banner that reads: "[*] Starting passive recon on target: example.com".
    7. Phishing Incident Logger: Prompt the analyst for three separate inputs: the sender_email, the recipient_email, and the malicious_link. Print a clean summary report displaying all three details under a "--- PHISHING REPORT ---" header.
    8. Custom Separator Alert: Create three variables: year = "2026", month = "12", and day = "19". Use a single print() function with the sep="-" parameter to output the timestamp 2026-12-19 followed by "[ALERT] Unauthorized SSH access".
    9. Interactive WHOIS Prompt: Ask the user for an IP address and the country of origin, then print a single sentence combining both inputs (e.g., "IP 41.58.100.12 originates from Nigeria.").

    Part 3: Type Conversion / Casting (Exercises 10–14)

    Focus: Converting input() strings into integers and floats, and converting numbers back into strings.
    10. Port Offset Calculator: Ask the user to enter a base port number (e.g., 8000). Convert the input to an integer, add 80 to it, and print the new alternate port number.
    11. Log File Concatenation Fix: The code below crashes with a TypeError. Fix it using type conversion so it prints cleanly without changing the + operator:
        failed_attempts = 12
        print("Alert: Detected " + failed_attempts + " failed logins!")
    12. CVSS Score Averager: Ask an analyst to input two vulnerability CVSS scores (e.g., 7.5 and 9.1). Convert both inputs to float, calculate their average, and print the result.
    13. Subnet Host Counter: Ask the user to input the number of available IP addresses in a subnet as a string (e.g., "256"). Convert it to an integer, subtract 2 (for the network and broadcast addresses), and print the usable host count.
    14. Boolean Flag Check: Ask the user to type "True" or "False" for whether a server is patched, store it, and convert it using bool(). Print the result and write a comment explaining what happens if the user types "False" (hint: non-empty strings convert to True in Python—a great security logic gotcha!).

    Part 4: Arithmetic Operators in Security (Exercises 15–20)

    Focus: Applying +, -, *, /, //, %, and ** to solve real-world security math.
    15. 4-Digit PIN Brute-Force Keyspace (**): A legacy router uses a numeric PIN. Ask the user for the PIN length (e.g., 4 or 6), convert it to an integer, and calculate the total possible combinations using 10 ** pin_length. Print the total combinations.
    16. Brute-Force Time Estimator (/): Using the total combinations from Exercise 15 (or hardcoding 10000), assume a cracking script can test 25 PINs per second. Calculate and print how many seconds it takes to test every single combination.
    17. Remaining Login Attempts (-): Set MAX_ATTEMPTS = 5. Ask the user how many failed login attempts have occurred so far (e.g., 3), convert it to an integer, and print how many attempts remain before lockout.
    18. Network Packet Payload Size (*): A single network packet carries 1460 bytes of payload data. Ask the user how many packets were captured during a file transfer, convert to an integer, and calculate the total data exfiltrated in bytes.
    19. Buffer Block Allocation (// and %): A security tool writes log data in fixed chunks of 64 bytes. Given a log message of 500 bytes, use floor division (//) to calculate how many full 64-byte blocks are filled, and use the modulus operator (%) to find how many leftover bytes remain.
    20. Caesar Cipher Index Wrap (%): In a classic Caesar cipher, letters are represented by numbers 0 to 25 (A=0, Z=25). Ask the user for a starting letter number (e.g., 24 for Y) and a shift key (e.g., 5). Calculate (letter_num + shift) % 26 to find the new wrapped letter index and print it.
    21. IPv4 Address Builder (sep): Ask the analyst to enter four separate network octets as strings (e.g., "192", "168", "10", "55"). Use a single print() statement with the sep="." parameter to assemble and display the complete IPv4 address.
    22. Live Port Scan Status (end): Simulate a clean terminal status update using two separate print() statements. The first should output "[*] Checking SSH port 22 on target ... " without moving to a new line (end=""), and the second should immediately print "[OPEN]" on the exact same line.
    23. SIEM Log Formatter (sep and end): Create four variables: timestamp = "14:35:02", severity = "HIGH", source_ip = "45.33.32.156", and event = "SQL_INJECTION". Use a single print() call with sep=" | " and end=" [LOGGED]\n" to output a structured Security Information and Event Management (SIEM) entry.
    24. Brute-Force Threshold Evaluator (>= and ==): Set LOCKOUT_THRESHOLD = 5. Ask the user to input the current number of failed login attempts, convert it to an integer, and store two Boolean variables:
        • is_locked: evaluates to True if failed attempts are greater than or equal to LOCKOUT_THRESHOLD.
        • is_exact_limit: evaluates to True if failed attempts are equal to LOCKOUT_THRESHOLD.
    Print both Boolean results with clear labels.
    25. CVSS Severity & Non-Standard Port Check (> and !=): Ask the user to input a vulnerability's cvss_score (convert to float) and the service port (convert to int). Print True or False for each of the following security checks without using if/else statements:
        • Is the vulnerability critical (cvss_score > 8.9)?
        • Is the service running on a non-standard web port (port != 443)?

2. Weekly Tasks — Cybersecurity-Oriented Applications
    A. Target Recon Banner & Profile Generator [Beginner] — Prompt an operator for target hostname, IP
    address, primary open port, and OS type, then display a structured reconnaissance header.
    B. Brute-Force Keyspace & Time Estimator [Intermediate] — Accept character set size (e.g., 26 for
    lowercase, 62 for alphanumeric), password length, and attacker guesses per second; calculate total
    combinations and estimated cracking time in hours.
    C. Network Traffic & Bandwidth Audit Calculator [Challenge] — Request packet size (bytes), packets
    per second, and capture duration (seconds); compute total bytes, kilobytes (KB), megabytes (MB),
    and leftover bytes after 1024-byte block alignment
```
