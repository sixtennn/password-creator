import string
import secrets


def password_generator():
    try:
        user_length = int(input("How long do you want your passsword to be (16-30 is recommended): "))
    except ValueError:
        print("Please enter a number")
        exit()
    alphabet = string.ascii_letters + string.digits
    password = "".join(secrets.choice(alphabet) for i in range(user_length))
    return password
print(password_generator())
