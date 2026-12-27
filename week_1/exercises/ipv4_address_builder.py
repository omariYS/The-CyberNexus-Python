""" 21. IPv4 Address Builder (sep): Ask the analyst to enter four separate network octets as strings (e.g., "192", "168", "10", "55"). Use a single print() statement with the sep="." parameter to assemble and display the complete IPv4 address. """

ip_octet_1 = input("Enter the first octet of the IPV4: ")
ip_octet_1 = int(ip_octet_1)
ip_octet_2 = input("Enter the second octet of the IPV4: ")
ip_octet_2 = int(ip_octet_2)
ip_octet_3 = input("Enter the third octet of the IPV4: ")
ip_octet_3 = int(ip_octet_3)
ip_octet_4 = input("Enter the fourth octet of the IPV4: ")
ip_octet_4 = int(ip_octet_4)

print(ip_octet_1, ip_octet_2, ip_octet_3, ip_octet_4, sep=".")