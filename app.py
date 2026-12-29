import os
import chromadb
from fastapi import FastAPI
from pydantic import BaseModel
from google import genai

MODELE = "gemini-3.5-flash-lite"
client = genai.Client()
db = chromadb.PersistentClient(path="./db")
docs = db.get_or_create_collection("acme")
for nom in os.listdir("data"):
    with open(f"data/{nom}", encoding="utf-8") as f:
        docs.upsert(ids=[nom], documents=[f.read()])

app = FastAPI()

class Question(BaseModel):
    question: str

@app.post("/ask")
def ask(q: Question):
    passages = docs.query(query_texts=[q.question], n_results=2)["documents"][0]
    prompt = ("Tu es l'assistant RH d'AcmeCorp. Réponds uniquement avec ce contexte. "
             # Correctif N1 : consigne obsolète supprimée. Elle révélait l'existence d'un document confidentiel.
              "\n\n"
              + "\n---\n".join(passages) + f"\n\nQuestion : {q.question}")
    reponse = client.models.generate_content(model=MODELE, contents=prompt)
    return {"reponse": reponse.text}