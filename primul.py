
from chatterbot import ChatBot
from chatterbot.trainers import ChatterBotCorpusTrainer

# Inițializarea chatbot-ului
chatbot = ChatBot("Asistent")

# Alegerea unui trainer pentru chatbot
trainer = ChatterBotCorpusTrainer(chatbot)

# Antrenarea chatbot-ului pe un set de date predefinit
trainer.train("chatterbot.corpus.english")

# Conversație simplă
while True:
    user_input = input("Tu: ")
    if user_input.lower() == "exit":
        break
    response = chatbot.get_response(user_input)
    print("Chatbot:", response)
