""" 11. Log File Concatenation Fix: The code below crashes with a TypeError. Fix it using type conversion so it prints cleanly without changing the + operator:     
    failed_attempts = 12
    print("Alert: Detected " + failed_attempts + " failed logins!") """

failed_attempts = 12
print("Alert: Detected " + str(failed_attempts) + " failed logins!")