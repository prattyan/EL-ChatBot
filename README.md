# ChatPy: Memory-Enabled Python Chatbot

ChatPy is a simple Python chatbot that remembers your name and responds to basic conversational intents. It demonstrates basic natural language processing and state management in Python.

## Features
- Greets the user and asks for their name
- Remembers the user's name throughout the conversation
- Responds to greetings, questions about its name, requests for help, and farewells
- Allows the user to update their name during the chat
- Friendly fallback response for unrecognized input

## How to Run
1. Make sure you have Python 3 installed.
2. Clone this repository or download the files.
3. Open a terminal and navigate to the project directory.
4. Run the chatbot:
   ```powershell
   python main.py
   ```

## Example Conversation
```
ChatPy: Hi! I’m your memory-enabled chatbot. What’s your name? John
ChatPy: Nice to meet you, John!
You: hello
ChatPy: Hello John!
You: how are you
ChatPy: I'm doing great, thanks for asking John!
You: my name is Alice
ChatPy: Nice to meet you, Alice!
You: bye
ChatPy: Goodbye Alice! Have a great day!
```

## Customization
- You can add more intents and responses by editing the `responses` and `keywords` dictionaries in `main.py`.

## License
This project is open source and free to use for educational purposes.
