def chatbot():
    print("Welcome to OpenSource AI Assistant!")

    while True:
        question = input("You: ").lower()

        if question == "exit":
            print("Bot: Goodbye!")
            break

        elif "hello" in question:
            print("Bot: Hello! How can I help?")

        elif "help" in question:
            print("Bot: I am an open-source chatbot.")

        elif "ai" in question:
            print("Bot: AI stands for Artificial Intelligence.")

        else:
            print("Bot: Sorry, I don't understand yet.")

chatbot()
