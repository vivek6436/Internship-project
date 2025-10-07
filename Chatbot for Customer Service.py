def chatbot():
    print("🤖 Customer Service Bot: Hello! How can I help you today?")
    
    while True:
        user_input = input("You: ").lower()

        # Exit condition
        if any(word in user_input for word in ["bye", "exit", "quit"]):
            print("🤖 Bot: Thank you for chatting with us. Goodbye!")
            break

        # Greeting
        elif any(word in user_input for word in ["hi", "hello", "hey"]):
            print("🤖 Bot: Hello! How can I assist you?")

        # Working hours
        elif "working hours" in user_input or "open" in user_input or "close" in user_input:
            print("🤖 Bot: Our working hours are 9 AM to 5 PM, Monday to Friday.")

        # Location
        elif "location" in user_input or "where are you" in user_input:
            print("🤖 Bot: We are located at 123 Main Street, New York City.")

        # Order status
        elif "order" in user_input and "status" in user_input:
            print("🤖 Bot: Please provide your order ID to check the status.")

        # Returns or refund
        elif "return" in user_input or "refund" in user_input:
            print("🤖 Bot: You can request a return within 30 days of purchase. Refunds are processed within 5 business days.")

        # Default response
        else:
            print("🤖 Bot: I'm sorry, I didn't understand that. Could you please rephrase?")

# Run the chatbot
chatbot()
