""" 12. CVSS Score Averager: Ask an analyst to input two vulnerability CVSS scores (e.g., 7.5 and 9.1). Convert both inputs to float, calculate their average, and print the result. """

print("Enter CVSS scores: ")
cvss_score_1 = input()
cvss_score_1 = float(cvss_score_1)
cvss_score_2 = input()
cvss_score_2 = float(cvss_score_2)

print(f"The average score of the two CVSS scores {cvss_score_1} and {cvss_score_2} is: {(cvss_score_1 + cvss_score_2) / 2}")