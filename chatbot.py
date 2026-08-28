def get_response(user_input):
    
    #returns a predefined response based on user input.
    
 
    #convert input to lowercase for -insenstive matching
    user_input=user_input.lower().strip()

    #define rules and responses
    if user_input in ["hello","hi","hey","hola"]:
        return "Hi! how can I help you today?"
    elif user_input in["how are you","how are you doing","how's it going"]:
        return "I'm fine, thanks! How about you?"
    elif user_input in ["bye","goodbye","see you","cya","later"]:
        return "Goodbye! Have agreat say!"
    elif user_input in["what is your name","who are you","your name"]:
        return "I'm a simple rule-chatot.you can call me chatbot"
    elif user_input in ["help","what can you do"]:
        return "I can respond to greetings about how I'm doing, and say goodbye. Try saying 'hello','how are you',or 'bye'!"
    elif user_input in ["thanks","thank you","txt"]:
        return "You're welcome!"
    else:
        return "I'm not sure to respond to chat to that.Try saying 'hello',how are you', or 'bye'."
def chat():
    # Main chat loop that continuously accepts user input.
    print("Welcome to the ChatBot!")
    print("Type 'bye' to exit or 'help' to see what I can do.")
    print("-"*50)
    while True:
        user_input=input("You:").strip()

        if user_input.lower() in ["exit","quit"]:
            print("Chatbot:Goodbye! Have a great day!")
            break
        response=get_response(user_input)
        print(f"ChatBot:{response}")

#Rub the chatbot
if __name__=="__main__":
    chat()