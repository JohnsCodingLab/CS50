def main():
    sentence = input()
    sentence = convert(sentence)
    print(sentence)


def convert(emoji):
    emoji = emoji.replace(":)", "🙂")
    emoji = emoji.replace(":(", "🙁")
    return emoji


main()
