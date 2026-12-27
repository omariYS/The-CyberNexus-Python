""" 18. Network Packet Payload Size (*): A single network packet carries 1460 bytes of payload data. Ask the user how many packets were captured during a file transfer, convert to an integer, and calculate the total data exfiltrated in bytes. """

PAYLOAD_PER_PACKET = 1460

packets_captured = input("Enter how many packets are captured: ")
packets_captured = int(packets_captured)

total_payload_captured = packets_captured * PAYLOAD_PER_PACKET

print(f"Total of {packets_captured} packets are packets are captured with a combined total of {total_payload_captured} bytes of payload")