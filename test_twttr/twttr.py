def main():
    text = input("Input: ")
    output = shorten(text)
    print("Output:", output)

def shorten(word):
    complete_word = ""
    for letter in word:
        if letter.lower() not in ["a", "e", "i", "o", "u"]:
            complete_word += letter
    return complete_word


if __name__ == "__main__":
    main()
