import random

# Function for chatbot responses
def chatbot(user_input):
    user_input = user_input.lower()

    greetings = ["hello", "hi", "hey"]
    how_are_you = ["how are you", "how r you", "how do you do"]

    if user_input in greetings:
        return random.choice(["Hi!", "Hello!", "Hey there! "])

    elif user_input in how_are_you:
        return random.choice(["I am fine ", "Doing great!", "I'm good, thanks!"])

    elif "your name" in user_input:
        return "I am a simple Python chatbot "

    elif user_input == "bye":
        return "Goodbye "

    else:
        return "Sorry, I don't understand that."

# Main loop
print("🤖 Chatbot Started (type 'bye' to exit)")

while True:
    user = input("You: ")
    response = chatbot(user)
    print("Bot:", response)

    if user.lower() == "bye":
        break