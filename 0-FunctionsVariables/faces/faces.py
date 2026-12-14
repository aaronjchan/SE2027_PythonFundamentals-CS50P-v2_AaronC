# Prints the converted form of the user's input
def main():
    print(convert(input("Enter message: ")))


# Converts any happy or sad faces in text to emojis
def convert(message):
    return message.replace(":)", "🙂").replace(":(", "🙁")


if __name__ == "__main__":
    main()
