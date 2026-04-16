import requests
import json
import os
from dotenv import load_dotenv
load_dotenv()

API_KEY = os.getenv("OPENAI_API_KEY")
URL = "https://api.openai.com/v1/chat/completions"

chat_history = []

def send_message():
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": "gpt-4o-mini",
        "messages": chat_history
    }

    response = requests.post(URL, headers=headers, data=json.dumps(data))
    
    if response.status_code != 200:
        print("Error:", response.text)
        return "Something went wrong!"

    result = response.json()
    return result["choices"][0]["message"]["content"]


print("=== Chat Console App ===")
print("Commands: /exit /clear /history\n")

while True:
    user_input = input("You: ")

    if user_input == "/exit":
        break

    elif user_input == "/clear":
        chat_history.clear()
        print("Chat cleared\n")
        continue

    elif user_input == "/history":
        for msg in chat_history:
            print(f"{msg['role']}: {msg['content']}")
        print()
        continue

    chat_history.append({
        "role": "user",
        "content": user_input
    })

    reply = send_message()
    print("Bot:", reply, "\n")

    chat_history.append({
        "role": "assistant",
        "content": reply
    })