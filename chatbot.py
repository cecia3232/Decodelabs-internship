def get_response(user_input):
    text = user_input.lower().strip()

    if  text == "hello" or text == "hi":
        return "Hello! How can I help you?"
    elif "your name" in text:
        return "I'm cecia, a simple chatbot."
    elif "how are you" in text:
        return "I'm doing well, thanks for asking!"
    elif "what is ai?" in text:
        return "AI stands for artificial intelligence."
    elif "joke" in text:
        return "Why don't programmers like nature? Too many bugs."
    else:
        return "I'm not sure how to respond to that. Can you try rephrasing?"


def main():
    print("Chatbot: Hi! I'm cecia , a chatbot. Type 'bye' to exit.")
    while True:
        user_input = input("You: ")
        if user_input.lower().strip() in ("bye", "quit", "exit"):
            print("Chatbot: Goodbye! Have a great day.")
            break
        response = get_response(user_input)
        print("Chatbot:", response)


if __name__ == "__main__":
    main()

