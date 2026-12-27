""" 7. Phishing Incident Logger: Prompt the analyst for three separate inputs: the sender_email, the recipient_email, and the malicious_link. Print a clean summary report displaying all three details under a "--- PHISHING REPORT ---" header. """

sender_email = input("Enter Sender Email: ")
recipient_email = input("Enter Recipient Email: ")
malicious_link = input("Enter Malicious Link: ")

print("\n--- PHISHING REPORT ---\n")
print(f"Sender Email: {sender_email}")
print(f"Recipient Email: {recipient_email}")
print(f"Malicious Link: {malicious_link}")