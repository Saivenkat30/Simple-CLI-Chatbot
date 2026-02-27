
print("🤖 ChatBot: Hello! Type 'exit' to end the chat.")

while True:
    user_input = input("You: ").lower()

    if user_input == "exit":
        print("🤖 ChatBot: Goodbye! Have a nice day.")
        break

    elif user_input in ["hi", "hello", "hey"]:
        print("🤖 ChatBot: Hello! How can I help you?")

    elif "your name" in user_input:
        print("🤖 ChatBot: I am a simple CLI chatbot.")

    elif "help" in user_input:
        print("🤖 ChatBot: I can answer basic questions!")

    elif "time" in user_input:
        import datetime
        now = datetime.datetime.now().strftime("%H:%M:%S")
        print("🤖 ChatBot: Current time is", now)

    elif "what can you do" in user_input:
        print("🤖 ChatBot: I can respond to greetings and simple questions.")

    else:
        print("🤖 ChatBot: Sorry, I don't understand that.")