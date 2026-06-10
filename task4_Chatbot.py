# Basic Rule-Based Chatbot

def chatbot_response(user_input):
    user_input = user_input.lower()

    if user_input == "hello":
        return "Hi!"
    elif user_input == "how are you":
        return "I'm fine, What about you!"
    elif user_input == "fine":
        return "ok good!"
    elif user_input == "what are you doing":
        return "nothing special!"
    elif user_input == "bye":
        return "Goodbye!"
    else:
        return "I don't understand that."

print("Chatbot started. Type 'bye' to exit.")

while True:
    user_input = input("You: ")

    response = chatbot_response(user_input)
    print("Bot:", response)

    if user_input.lower() == "bye":
        break