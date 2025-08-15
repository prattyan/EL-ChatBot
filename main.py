import random

# Dictionary of intents and responses (some will include placeholders for name)
responses = {
    "greeting": ["Hello {name}!", "Hi {name}, how can I help you?", "Hey {name}, nice to see you!"],
    "how_are_you": ["I'm doing great, thanks for asking {name}!", "I’m fine {name}, how about you?", "All good here, {name}!"],
    "name": ["I’m ChatPy, your Python chatbot.", "They call me ChatPy!", "I'm just your friendly chatbot."],
    "help": ["I can chat, answer basic questions, or keep you company.", "Try saying hello or asking my name."],
    "goodbye": ["Goodbye {name}! Have a great day!", "Bye {name}! Take care.", "See you next time, {name}!"]
}

# Keywords for each intent
keywords = {
    "greeting": ["hello", "hi", "hey"],
    "how_are_you": ["how are you", "how's it going"],
    "name": ["your name", "who are you"],
    "help": ["help", "what can you do"],
    "goodbye": ["bye", "goodbye", "see you"],
    "set_name": ["my name is", "i am"]
}

# Default memory
memory = {"name": "friend"}


# Ask for user's name at the start
user_name = input("ChatPy: Hi! I’m your memory-enabled chatbot. What’s your name? ").strip()
if user_name:
    memory["name"] = user_name.capitalize()
    print(f"ChatPy: Nice to meet you, {memory['name']}!")
else:
    print("ChatPy: I'll call you friend!")

while True:
    user_input = input("You: ").lower()

    # Check if user is introducing their name
    if any(phrase in user_input for phrase in keywords["set_name"]):
        memory["name"] = user_input.split()[-1].capitalize()
        print(f"ChatPy: Nice to meet you, {memory['name']}!")
        continue

    found_intent = None
    for intent, words in keywords.items():
        if intent == "set_name":
            continue  # already handled above
        if any(word in user_input for word in words):
            found_intent = intent
            break

    if found_intent:
        reply = random.choice(responses[found_intent])
        print("ChatPy:", reply.format(name=memory["name"]))
        if found_intent == "goodbye":
            break
    else:
        print(f"ChatPy: Hmm... I’m not sure I understand that, {memory['name']}.")
