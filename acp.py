
from textblob import TextBlob
from colorama import Fore, init
import re

init(autoreset=True)

print(Fore.CYAN + "WELCOME TO SENTIMENT SPY!")

user_name = input("Please enter your name: ").strip()

if not user_name:
    user_name = "mystery user"

conversation_history = []

print(Fore.GREEN + f"Hello, Agent {user_name}!")
print("Enter a sentence to analyze its sentiment.")
print("Commands: history, stats, reset, exit")

def analyze_sentiment(text):
    polarity = TextBlob(text).sentiment.polarity

    if polarity > 0.25:
        sentiment = "positive"
        emoji = "😊"
        color = Fore.GREEN

    elif polarity < -0.25:
        sentiment = "negative"
        emoji = "😒"
        color = Fore.RED

    else:
        sentiment = "neutral"
        emoji = "😐"
        color = Fore.YELLOW

    conversation_history.append((text, polarity, sentiment))

    print(color + f"Polarity: {polarity:.2f}")
    print(color + f"Sentiment: {sentiment} {emoji}")

def show_history():
    if not conversation_history:
        print("No conversation history to display.")
    else:
        print(Fore.CYAN + "\nCONVERSATION HISTORY")

        for idx, (text, polarity, sentiment) in enumerate(conversation_history, 1):
            print(f"{idx}. {text} | Polarity: {polarity:.2f} | Sentiment: {sentiment}")


def show_statistics():
    total = len(conversation_history)

    if total == 0:
        print("No data available for statistics.")
        return

    positive = sum(1 for item in conversation_history if item[2] == "positive")
    negative = sum(1 for item in conversation_history if item[2] == "negative")
    neutral = sum(1 for item in conversation_history if item[2] == "neutral")

    print(Fore.CYAN + "\nSENTIMENT STATISTICS")
    print(f"Total sentences: {total}")
    print(f"Positive: {positive}")
    print(f"Negative: {negative}")
    print(f"Neutral: {neutral}")

    print(f"Positive percentage: {positive / total * 100:.1f}%")
    print(f"Negative percentage: {negative / total * 100:.1f}%")
    print(f"Neutral percentage: {neutral / total * 100:.1f}%")


# Function to generate final report
def final_report():
    print(Fore.CYAN + "\n========== FINAL MISSION REPORT ==========")
    print(f"Agent: {user_name}")

    show_statistics()

    print(Fore.GREEN + "\nMISSION COMPLETED!")
    print("Thank you for using Sentiment Spy.")


while True:

    user_input = input(Fore.WHITE + "\nEnter a sentence: ").strip()
    command = user_input.lower()

    if not user_input:
        print(Fore.RED + "Please enter a sentence.")
        continue

    if re.fullmatch(r"(exit|quit|bye)", command):
        final_report()
        break

    elif re.fullmatch(r"(reset|clear)", command):
        conversation_history.clear()
        print(Fore.GREEN + "Conversation history and statistics cleared.")

    elif re.fullmatch(r"(history|previous)", command):
        show_history()

    elif re.fullmatch(r"(stats|statistics|report)", command):
        show_statistics()

    else:
        analyze_sentiment(user_input)
