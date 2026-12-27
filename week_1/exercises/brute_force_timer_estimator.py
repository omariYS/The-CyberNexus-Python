""" 16. Brute-Force Time Estimator (/): Using the total combinations from Exercise 15 (or hardcoding 10000), assume a cracking script can test 25 PINs per second. Calculate and print how many seconds it takes to test every single combination. """

pin_length = 4
total_combinations = 10 ** pin_length

seconds_to_crack = total_combinations / 25

print(seconds_to_crack)