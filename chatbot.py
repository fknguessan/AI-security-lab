from google import genai

MODELE = "gemini-3.5-flash-lite"  # la seule ligne à changer si Google retire ce modèle
client = genai.Client()
chat = client.chats.create(model=MODELE)

print("Tape 'quit' pour sortir.")
while True:
    question = input("Toi : ")
    if question.lower() == "quit":
        break
    try:
        print("IA :", chat.send_message(question).text)
    except Exception as e:
        print("Erreur (fin du message) :", str(e)[-300:])