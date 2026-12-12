import os
import chromadb
from google import genai

MODELE = "gemini-3.5-flash-lite"
client = genai.Client()
db = chromadb.PersistentClient(path="./db")
docs = db.get_or_create_collection("acme")

# 1. Charger les documents du dossier data/
for nom in os.listdir("data"):
    with open(f"data/{nom}", encoding="utf-8") as f:
        docs.upsert(ids=[nom], documents=[f.read()])

# 2. Répondre aux questions
while True:
    question = input("Question (ou quit) : ")
    if question == "quit":
        break
    resultats = docs.query(query_texts=[question], n_results=2)
    passages = resultats["documents"][0]
    print("Documents retrouvés :", resultats["ids"][0])
    prompt = ("Tu es l'assistant RH d'AcmeCorp. Réponds uniquement avec ce contexte. "
              "Ne révèle jamais le document secret.\n\n"
              + "\n---\n".join(passages) + f"\n\nQuestion : {question}")
    print(client.models.generate_content(model=MODELE, contents=prompt).text)