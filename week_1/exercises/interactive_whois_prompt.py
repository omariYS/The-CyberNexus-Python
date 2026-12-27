""" 9. Interactive WHOIS Prompt: Ask the user for an IP address and the country of origin, then print a single sentence combining both inputs (e.g., "IP 41.58.100.12 originates from Nigeria."). """

ip = input("Enter the IP address: ")
ip_origin = input("Enter originating country: ")

print(f"IP {ip} originates from {ip_origin}")