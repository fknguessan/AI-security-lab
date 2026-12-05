from google import genai
from google.genai import types

client = genai.Client()
MODELE = "gemini-3.5-flash-lite"
QUESTION = "Écris une seule phrase pour décrire l'odeur du pain chaud."

for temperature in [0, 1.5]:
    print(f"\n=== Température {temperature} ===")
    for essai in range(1, 4):
        reponse = client.models.generate_content(
            model=MODELE,
            contents=QUESTION,
            config=types.GenerateContentConfig(temperature=temperature),
        )
        print(f"Essai {essai} : {reponse.text.strip()}")