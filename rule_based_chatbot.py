
import re
import random

# Define chatbot intents and their responses
intents = {
    "greeting": {
        "patterns": [r"\bhello\b", r"\bhi\b", r"\bhey\b"],
        "responses": [
            "Hello! How can I help you?",
            "Hi there! Nice to meet you.",
            "Hey! How are you doing?"
        ]
    },

    "name": {
        "patterns": [r"\bwhat is your name\b", r"\bwho are you\b"],
        "responses": [
            "I am a simple Python chatbot.",
            "You can call me ChatBot!"
        ]
    },

    "help": {
        "patterns": [r"\bhelp\b", r"\bwhat can you do\b"],
        "responses": [
            "I can greet you, tell you my name, and respond to simple questions."
        ]
    },

    "feeling": {
        "patterns": [r"\bhow are you\b", r"\bhow do you feel\b"],
        "responses": [
            "I'm doing great! Thanks for asking.",
            "I'm fine. How about you?"
        ]
    },

    "goodbye": {
        "patterns": [r"\bbye\b", r"\bgoodbye\b", r"\bexit\b", r"\bquit\b"],
        "responses": [
            "Goodbye! Have a wonderful day.",
            "See you later!"
        ]
    }
}


# Function to clean user input
def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", "", text)
    return text.strip()


# Function to identify intent and generate response
def get_response(user_input):

    cleaned_input = clean_text(user_input)

    for intent, data in intents.items():

        for pattern in data["patterns"]:

            if re.search(pattern, cleaned_input):
                return random.choice(data["responses"])

    return "Sorry, I don't understand. Could you rephrase that?"


# Main chatbot conversation
def chatbot():

    print("ChatBot: Hello! Welcome. Type 'bye' to exit.")

    while True:

        user_input = input("You: ")

        if not user_input.strip():
            print("ChatBot: Please enter a message.")
            continue

        response = get_response(user_input)

        print("ChatBot:", response)

        if clean_text(user_input) in ["bye", "goodbye", "exit", "quit"]:
            break


# Start the chatbot
if __name__ == "__main__":
    chatbot()
