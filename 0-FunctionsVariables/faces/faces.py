def main():
    print(convert(input("Enter message: ")))


def convert(message):
    return message.replace(":)", "🙂").replace(":(", "🙁")


main()
