""" 23. SIEM Log Formatter (sep and end): Create four variables: timestamp = "14:35:02", severity = "HIGH", source_ip = "45.33.32.156", and event = "SQL_INJECTION". Use a single print() call with sep=" | " and end=" [LOGGED]\n" to output a structured Security Information and Event Management (SIEM) entry. """

timestamp = "14:35:02"
severity = "HIGH"
source_ip = "45.33.32.156"
event = "SQL_INJECTION"

print(timestamp, severity, source_ip, event, sep=" | ", end=" [LOGGED]")