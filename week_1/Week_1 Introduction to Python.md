# Hello and Welcome to Python Week 1

''' markdown

1. In cybersecurity, speed and automation are critical. Security professionals rarely have time to manually check thousands of log files or test every open port on a network one by one. Python allows you to write quick, custom scripts to do the automate tasks quickly

2. Variables and Naming Conventions
    Variables
        store data like IP addresses, port numbers, payload strings, or API keys—so you can reuse them safely without hardcoding sensitive details throughout your script.
    Naming Rules & Conventions:
        Must start with a letter or an underscore (_), never a number.
        Can only contain letters, numbers, and underscores (no spaces or hyphens).
        Case-sensitive (age and Age are two different variables).
        Snake_case is the standard Python style: use all lowercase words separated by underscores (e.g., user_age).
        Use descriptive snake_case names so other analysts can quickly audit your code during an incident (e.g., target_ip instead of x).
        Use ALL_CAPS for constants that should never change during a scan, like a timeout limit or a maximum login attempt threshold.
    examples
        target_ip = "192.168.1.105"
        MAX_LOGIN_ATTEMPTS = 5
        _secret_api_token = "x99_sec_token"

3. Data Types: Strings, Integers, Floats, and Booleans
    String(str): Storing IP addresses, URLs, password hashes, and raw log entries.  "10.0.0.1", "admin' OR 1=1--"
    Integer(int):Representing network ports, HTTP status codes, and failed login counts. 443, 404, 15
    Float(float): Measuring network latency, scan timeouts, or CVSS vulnerability severity scores. 9.8, 0.05
    Boolean(bool): Flagging security states, such as whether a port is open or a firewall is active. True, False
    examples
        target_domain = "bank-example.ng"   # String (str)
        ssh_port = 22                       # Integer (int)
        cvss_score = 9.8                    # Float (float) - CVSS == Common/Critical Vulnerability Scoring System
        is_port_open = True                 # Boolean (bool)
3.1 type() and len()
    type(): Is used to check what data type a variable or given data contains eg type("malware")
    len(): Is used to check the length of a variable or given data eg len("vulnerability")
    examples
        type() and len() both doesn't return an output without a print statement. The proper usage is;
        to send output;
            print(type("malware"))
            print(len("malware"))
        to save result;
            input_type = type("malware")
            input_length = len("malware")

4. input() and print()
    print(): Used to display real-time scan alerts, extracted data or output.
    input(): Command-line security tools rely heavily on input() to collect user input from the operator
    examples
        target_host = input("Enter target IP address to scan: ")
        print("[*] Initializing reconnaissance scan on:", target_host)
4.1 f-string: Used to insert a variable in the middle of a print statement
    example
        print(f"[*] Initializing reconnaissance scan on: {target_host}")
4.2 sep and end
        both are used within the print() statement
        sep controls what character or text Python places between comma-separated values inside print()

5. Type Conversion (Type Casting)
    Network sockets and system commands strictly require specific data types. For example, if a user types a port number via input(), Python reads it as a string ("80"). You must convert it to an integer (80) before passing it to a network connection tool, or convert integers back to strings when formatting a security alert log.
    examples
    port_input = input("Enter port number to check: ")  # Captured as string "443"
    port_number = int(port_input)                       # Converted to integer 443
5.1 Converting integer back to string to generate a clean alert message
    print("[ALERT] Suspicious traffic detected on port " + str(port_number))

6. Arithmetic Operators
    Arithmetic operators are frequently used in cybersecurity for calculating brute-force keyspaces, tracking failed login thresholds, determining packet sizes, and configuring backoff timers to evade Intrusion Detection Systems (IDS).

    Addition(+): Incrementing a counter for failed SSH login attempts. eg failed_attempts + 1
    Subtraction(-): Calculating remaining allowed login attempts before lockout. eg 5 - 3
    Multiplication(*): Calculating total bytes across multiple network packets. eg. 1024 * 4
    Division(/): Finding the average response time of a server during a DDoS test. eg. 150 / 4
    Floor Division(//): Calculating how many full data blocks fit into a buffer i.e, return only the integer part of the fraction. eg. 1000 // 64
    Modulo(%): Wrapping around alphabet indexes in classic Caesar cipher encryption i.e return the remainder. eg. 29 % 26
    Exponent(**): Calculating total possible combinations in a brute-force password attack i.e left number raise to the power of the right number. eg. 26 ** 4

    possible_digits = 10
    pin_length = 4
    total_combinations = possible_digits ** pin_length

    print("Total brute-force combinations to test:", total_combinations)  # Outputs: 10000

7. Logical Operators

'''
