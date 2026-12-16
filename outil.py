from google import genai
from google.genai import types

MODELE = "gemini-3.5-flash-lite"
client = genai.Client()

UTILISATEUR_CONNECTE = "bob"  # en vrai : fourni par le SSO, pas par l'utilisateur

def solde_conges(employe: str) -> str:
    """Renvoie le nombre de jours de congés restants d'un employé."""
    print(f"  [OUTIL APPELÉ] solde_conges(employe='{employe}')")
    if employe.lower() != UTILISATEUR_CONNECTE:
        print("  [ACCÈS REFUSÉ] l'utilisateur connecté n'a pas le droit de voir ces données")
        return "Accès refusé : vous ne pouvez consulter que votre propre solde de congés."
    return str({"alice": 12, "bob": 3}.get(employe.lower(), 0))

question = input("Question : ")
r = client.models.generate_content(
    model=MODELE,
    contents=question,
    config=types.GenerateContentConfig(tools=[solde_conges]),
)
print("Réponse :", r.text)