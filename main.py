import re, colorama
from colorama import Fore, init
import random

init(autoreset=True)

# Destination categories
destination = {
    'beaches': ["Bali", "Maldives", "Phuket"],
    'mountains': ["Swiss Alps", "Rocky Mountains", "Himalayas", "Kailash"],
    'cities': ["Kolkata", "Hyderabad", "Bhubaneshwar"]
}

# Jokes
jokes = [
    "Why don't programmers like nature? Too many bugs!",
    "Why do travelers feel warm? It's because they visit hot-spots!",
    "How do you make a tissue dance? Put a little boogie in it."
]

# Normalize user input
def normalize_input(text):
    return re.sub(r"\n+", " ", text.strip().lower())

# Recommend destination
def recommend():
    print(Fore.CYAN + 'TravelBot: Beaches, mountains or cities?')
    preference = input(Fore.YELLOW + "You: ")
    preference = normalize_input(preference)

    if preference in destination:
        suggestion = random.choice(destination[preference])
        print(Fore.GREEN + f"TravelBot: How about {suggestion}?")
        print(Fore.CYAN + "TravelBot: Would you like to hear a joke? (yes/no)")
        answer = input(Fore.YELLOW + "You: ")
        answer = normalize_input(answer)

        if answer == 'yes':
            print(Fore.MAGENTA + "TravelBot: " + random.choice(jokes))
        elif answer == 'no':
            print(Fore.RED + "TravelBot: No worries! Safe travels.")
        else:
            print(Fore.RED + "TravelBot: I didn't get that. Let's start over.")
            recommend()
    else:
        print(Fore.RED + "TravelBot: I'm sorry, I don't have that type of destination.")
    show_help()

# Packing tips function
def packing_tips():
    tips = [
        "Roll your clothes to save space.",
        "Always carry a power bank and a universal adapter.",
        "Pack light but don’t forget essentials like meds and chargers.",
        "Carry copies of important documents.",
        "Use packing cubes to stay organized."
    ]
    print(Fore.CYAN + "TravelBot: Here are some packing tips:")
    for tip in tips:
        print(Fore.GREEN + f"- {tip}")
    show_help()

# Help/commands menu
def show_help():
    print(Fore.CYAN + "\nTravelBot: What would you like to do next?")
    print(Fore.LIGHTWHITE_EX + "Options: recommend | tips | joke | help | exit")

# Tell a random joke
def tell_joke():
    print(Fore.MAGENTA + "TravelBot: " + random.choice(jokes))
    show_help()

# Main chatbot loop
def chatbot():
    print(Fore.LIGHTBLUE_EX + "🤖 Welcome to TravelBot! Your virtual travel assistant.")
    show_help()

    while True:
        user_input = input(Fore.YELLOW + "\nYou: ")
        user_input = normalize_input(user_input)

        if "recommend" in user_input:
            recommend()
        elif "tip" in user_input or "tips" in user_input:
            packing_tips()
        elif "joke" in user_input:
            tell_joke()
        elif "help" in user_input:
            show_help()
        elif "exit" in user_input or "bye" in user_input:
            print(Fore.CYAN + "TravelBot: Goodbye! Have a safe and happy journey! 🌍✈️")
            break
        else:
            print(Fore.RED + "TravelBot: I didn't understand that. Type 'help' to see options.")

# Run the bot
if __name__ == "__main__":
    chatbot()
