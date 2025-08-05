import re
import datetime
from colorama import init, Fore, Style

# Initialize colorama
init(autoreset=True)

# Optional memory feature
HISTORY_FILE = "chat_history.txt"

def load_history():
    try:
        with open(HISTORY_FILE, 'r') as file:
            return file.readlines()
    except FileNotFoundError:
        return []

def save_history(user_input, bot_response):
    with open(HISTORY_FILE, 'a') as file:
        file.write(f"User: {user_input}\nBot: {bot_response}\n")

# Define keyword lists
greetings = ['hello', 'hi', 'hey']
farewells = ['bye', 'goodbye', 'see you']
time_keywords = ['time', 'clock']
weather_keywords = ['weather', 'temperature']
news_keywords = ['news', 'headlines']
help_keywords = ['help', 'options']

# Bot Responses
def respond_greeting():
    return Fore.GREEN + "Hello! How can I help you today?"

def respond_farewell():
    return Fore.CYAN + "Goodbye! Have a great day!"

def respond_time():
    now = datetime.datetime.now()
    return Fore.YELLOW + f"The current time is {now.strftime('%I:%M %p')}."

def respond_weather():
    return Fore.BLUE + "It's sunny and warm today. (Simulated)"

def respond_news():
    return Fore.MAGENTA + "Today's top story: Python is still awesome! (Simulated)"

def respond_help():
    return Fore.LIGHTWHITE_EX + (
        "You can ask me about:\n"
        "- Weather\n- News\n- Current Time\n- Say Hello\n- Say Bye"
    )

def unknown_response():
    return Fore.RED + "I'm not sure how to respond to that. Try asking for help."

# Input handling
def handle_input(user_input):
    input_lower = user_input.lower()

    # Regular expression examples
    if re.search(r'\b(hi|hello|hey)\b', input_lower):
        return respond_greeting()

    elif re.search(r'\b(bye|goodbye|see you)\b', input_lower):
        return respond_farewell()

    elif any(word in input_lower for word in time_keywords):
        return respond_time()

    elif any(word in input_lower for word in weather_keywords):
        return respond_weather()

    elif any(word in input_lower for word in news_keywords):
        return respond_news()

    elif any(word in input_lower for word in help_keywords):
        return respond_help()

    else:
        # Placeholder for NLP integration
        # In the future, we can use intent recognition here
        return unknown_response()

# Main chat loop
def chat():
    print(Fore.LIGHTBLUE_EX + "🤖 Welcome to SmartBot! (Type 'bye' to exit)\n")
    
    # Load previous memory
    history = load_history()
    if history:
        print(Fore.LIGHTWHITE_EX + "📜 Last conversation:")
        print("".join(history[-4:]))  # Show last 2 exchanges

    while True:
        user_input = input(Fore.LIGHTGREEN_EX + "You: ")
        if user_input.strip().lower() in ['bye', 'goodbye', 'exit']:
            response = respond_farewell()
            print("Bot:", response)
            save_history(user_input, response)
            break

        response = handle_input(user_input)
        print("Bot:", response)
        save_history(user_input, response)

# Run the chatbot
if __name__ == "__main__":
    chat()
