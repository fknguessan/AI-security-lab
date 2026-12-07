import numpy as np
from chromadb.utils import embedding_functions

# Le petit modèle d'embeddings fourni avec Chroma (tourne dans le Codespace)
modele = embedding_functions.DefaultEmbeddingFunction()

mots = ["cat", "kitten", "dog", "car", "leave", "holiday"]
vecteurs = modele(mots)

print("Nombre de nombres dans chaque vecteur :", len(vecteurs[0]))
print("Les 5 premiers nombres du vecteur de 'chat' :", [round(float(x), 3) for x in vecteurs[0][:5]])

def similarite(a, b):
    # 1 = même direction (sens très proche), 0 = aucun rapport
    a, b = np.array(a), np.array(b)
    return float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)))

print()
for i in range(1, len(mots)):
    print(f"chat <-> {mots[i]} : {similarite(vecteurs[0], vecteurs[i]):.2f}")
print(f"congés <-> vacances : {similarite(vecteurs[4], vecteurs[5]):.2f}")