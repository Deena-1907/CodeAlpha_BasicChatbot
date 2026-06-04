print("Welcome to Basic Chatbot!")
print("Type 'bye' to exit.\n")

while True:

    user_input = input("You: ").lower()

    if user_input == "hello":
        print("Bot: Hi! Nice to meet you.")

    elif user_input == "how are you":
        print("Bot: I'm fine, thanks!")

    elif user_input == "what is your name":
        print("Bot: I am a Basic Chatbot.")

    elif user_input == "bye":
        print("Bot: Goodbye!")
        input("Press Enter to exit...")
        break

    else:
        print("Bot: Sorry, I don't understand.")