def is_valid_email(email):
    if "@" in email and "." in email:
        at_index = email.index("@")
        dot_index = email.rindex(".")
        if at_index < dot_index and at_index > 0 and dot_index < len(email) - 1:
            return True
    return False
print(" Welcome to the Email Address Validator!")
while True:
    user_email = input("Please enter your email address: ")
    if is_valid_email(user_email):
        print("This is a valid email address.")
    else:
        print("Invalid email. Try again.")
