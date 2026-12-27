""" 13. Subnet Host Counter: Ask the user to input the number of available IP addresses in a subnet as a string (e.g., "256"). Convert it to an integer, subtract 2 (for the network and broadcast addresses), and print the usable host count. """

available_ip = input("Enter how many IP addresses are available: ")
available_ip = int(available_ip)

usable_ip = available_ip - 2

print(f"After removing network and broadcast addresses, there are {usable_ip} IP addresses from the original {available_ip} IP addresses available")