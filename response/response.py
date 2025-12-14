from validator_collection import checkers

def main():
    value = input("what's your email address: ")
    email_address = checkers.is_email(value)

    if email_address:
        print("Valid")
    else:
        print("Invalid")


if __name__ == "__main__":
    main()
