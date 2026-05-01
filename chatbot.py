def get_bot_response(user_input):
    user_input = user_input.lower()
    if "hello" in user_input or "hi" in user_input:
        return "Hi there! How can I help you today?"
    
    elif "how are you" in user_input:
        return "I'm doing great, thanks for asking! How about you?"
    
    elif "your name" in user_input:
        return "I am a simple Python Chatbot created for Task 4."
    
    elif "bye" in user_input or "goodbye" in user_input:
        return "Goodbye! Have a wonderful day!"
    
    else:
        return "I'm sorry, I don't understand that. Could you try asking something else?"

def start_chatbot():
    print("--- Welcome to Basic Chatbot ---")
    print("Type 'bye' to exit the conversation.")
    while True:
        user_text = input("\nYou: ")
        response = get_bot_response(user_text)
        
        print(f"Bot: {response}")
        if "bye" in user_text.lower():
            break

if __name__ == "__main__":
    start_chatbot()