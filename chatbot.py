def simple_chatbot():
    print("--- Basic Rule-Based Chatbot ---")
    print("Type 'bye', 'goodbye', or 'exit' to end the conversation.\n")
    print("Chatbot: Hello! I am a simple assistant. How can I help you today?")
    
    while True:
        # Take input from user, clean up spaces, and make it lowercase
        user_input = input("You: ").strip().lower()
        
        # Predefined rules for replies
        if user_input in ['hello', 'hi', 'hey']:
            print("Chatbot: Hi there! How's your day going?")
            
        elif user_input in ['how are you', 'how are you doing']:
            print("Chatbot: I'm just a bundle of Python code, but I'm doing great! Thanks for asking!")
            
        elif user_input in ['what is your name', 'who are you']:
            print("Chatbot: I am a basic rule-based chatbot built for my SAM AI internship project.")
            
        elif 'help' in user_input:
            print("Chatbot: I can answer basic greetings, tell you my purpose, or help you exit this chat.")
            
        elif user_input in ['bye', 'goodbye', 'exit']:
            print("Chatbot: Goodbye! Have a fantastic day!")
            break
            
        else:
            print("Chatbot: I am not sure how to respond to that yet. Can you try asking something else?")

if __name__ == "__main__":
    simple_chatbot()

