""" 14. Boolean Flag Check: Ask the user to type "True" or "False" for whether a server is patched, store it, and convert it using bool(). Print the result and write a comment explaining what happens if the user types "False" (hint: non-empty strings convert to True in Python—a great security logic gotcha!). """

is_server_patched = input("Enter patch status (True/False): ")
is_server_patched = bool(is_server_patched)

print(is_server_patched) # result will always resolve to true unless no input is sent because non-empty string is always true