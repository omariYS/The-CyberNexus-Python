""" 25. CVSS Severity & Non-Standard Port Check (> and !=): Ask the user to input a vulnerability's cvss_score (convert to float) and the service port (convert to int). Print True or False for each of the following security checks without using if/else statements:
        • Is the vulnerability critical (cvss_score > 8.9)?
        • Is the service running on a non-standard web port (port != 443)? """

cvss_score = input("Enter CVSS score: ")
cvss_score = float(cvss_score)

service_port = input("Enter Service Number: ")
service_port = int(service_port)

is_vulnerability_critical = cvss_score > 8.9
service_runnning_on_non_standard_port = service_port != 443

print(is_vulnerability_critical)
print(service_runnning_on_non_standard_port)