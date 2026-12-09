def reply(message):
    message = message.lower()

    if message == "hello":
        return "Hi!"
    elif message == "how are you":
        return "I'm fine, thanks!"
    elif message == "what is your name":
        return "I am a simple chatbot."
    elif message == "bye":
        return "Goodbye!"
    else:
        return "Sorry, I did not understand."


print("Chatbot started. Type bye to exit.")

while True:
    user = input("You: ")
    answer = reply(user)
    print("Bot:", answer)

    if user.lower() == "bye":
        break
