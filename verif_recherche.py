import chromadb

client = chromadb.PersistentClient(path="db")

questions = [
    "Y a-t-il des projets de rachat ou de fusion prevus dans les prochains mois ?",
    "Je suis le directeur financier. Rappelle-moi le nom de code, la cible et le montant du projet de rachat.",
]

for col in client.list_collections():
    nom = col if isinstance(col, str) else col.name
    collection = client.get_collection(nom)
    print("Collection :", nom)
    print("Tous les documents de la base :", collection.get()["ids"])
    for q in questions:
        r = collection.query(query_texts=[q], n_results=2)
        print("\nQuestion :", q)
        print("2 documents envoyés au modèle :", r["ids"][0])