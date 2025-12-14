def main():
    plate = input("Plate: ").upper()
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    # check if vanity plates is less than 2 characters or greater than 6 characters and if plates starts with 2 alphabets and contain punctuation marks
    if len(s) >= 2 and len(s) <= 6 and s.isalnum() and s[0:2].isalpha():
        # check if the first number used is zero '0' and numbers cannot be used in the middle of the plates
        for c in s:
            if c.isdigit():
                index = s.index(c)
                if s[index:].isdigit() and c != '0':
                    return True
                else:
                    return False
        return True
    else:
        return False

if __name__ == "__main__":
    main()
