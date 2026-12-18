import requests
import xml.etree.ElementTree as ET

def get_joke():
    url = "https://v2.jokeapi.dev/joke/Any?safe-mode"
    try:
        response = requests.get(url, timeout=5)
        data = response.json()
    except Exception:
        return "Sorry, the joke service is not working right now."

    if data.get("error"):
        return "Sorry, I couldn't get a joke."
    if data["type"] == "single":
        return data["joke"]
    return data["setup"] + "\n" + data["delivery"]
def get_news(how_many):
    url = "https://timesofindia.indiatimes.com/rssfeedstopstories.cms"
    response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
    root = ET.fromstring(response.content)

    news = ""
    count = 0
    for item in root.iter("item"):
        news = news + item.findtext("title") + "\n"
        count = count + 1
        if count == how_many:
            break
    return get_news


print("Hi! I'm Pixel, a bot. Type 'bye' to stop.")

while True:
    message = input("You: ").lower()

    if message == "bye":
        print("chitti: Goodbye!")
        break
    elif "hello" in message:
        print("chitti: Hello! Nice to meet you.")
    elif "name" in message:
        print("chitti: I'm Pixel, your first bot.")
    elif "joke" in message:
        print("chitti:", get_joke())
    elif "news" in message:
        number=input("chitti:How many headlines do you need?")
        if number .isdigit():
         print("chitti: Top news from India:")
         print("chitti",get_news(int(number)))
    
    else:
        print("chitti: I don't understand yet.")