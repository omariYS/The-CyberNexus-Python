""" 10. Port Offset Calculator: Ask the user to enter a base port number (e.g., 8000). Convert the input to an integer, add 80 to it, and print the new alternate port number. """

base_port_number = input("Enter port number: ")
alternate_port_number = int(base_port_number) + 80

print(f"New Port Number is: {alternate_port_number}")