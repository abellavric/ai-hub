import nltk
from nltk.chat.util import Chat, reflections

# Definirea perechilor de întrebări-răspuns
pairs = [
    (r"Salut", ["Salut!", "Bună!"]),
    (r"Cum te cheamă?", ["Sunt un chatbot!", "Mă poți numi Asistent."]),
    (r"Ce mai faci?", ["Sunt aici să te ajut!", "Mă simt grozav, tu?"]),
]

chatbot = Chat(pairs, reflections)

# Conversația
print("Chatbot: Salut! Scrie 'exit' pentru a ieși.")
while True:
    user_input = input("Tu: ")
    if user_input.lower() == "exit":
        break
    response = chatbot.respond(user_input)
    print("Chatbot:", response)