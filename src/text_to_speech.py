import pyttsx3


def main():
    engine = pyttsx3.init()

    while True:
        text = input("Enter text (type 'exit' to quit): ").strip()
        if text.lower() == "exit":
            print("Goodbye!")
            break

        if text:
            engine.say(text)
            engine.runAndWait()


if __name__ == "__main__":
    main()
