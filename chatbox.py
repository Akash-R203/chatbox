def chatbot():
    print("AI Chatbot: Hello! I can answer basic questions. Type 'exit' to quit.")
    while True:
        user_input = input("You: ").lower()
        if user_input == "exit":
            print("AI Chatbot: Goodbye!")
            break
        elif "hello" in user_input or "hi" in user_input:
            print("AI Chatbot: Hello there! How can I help you?")
        elif "your name" in user_input:
            print("AI Chatbot: I'm a simple AI chatbot created for learning purposes.")
        elif "ai" in user_input:
            print("AI Chatbot: AI means Artificial Intelligence – making machines think like humans.")
        elif "agent" in user_input:
            print("AI Chatbot: An agent is anything that perceives its environment and acts upon it.")
        elif "bye" in user_input:
            print("AI Chatbot: Bye! Have a great day.")
            break
        else:
            print("AI Chatbot: Sorry, I don’t understand that. Can you rephrase?")
# Run the chatbot
chatbot()