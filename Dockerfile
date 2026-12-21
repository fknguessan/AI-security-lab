# Image de base PRÉCISE et LÉGÈRE (correction F7, point 4).
# "3.12-slim" = toujours la même version de Python, et peu de logiciels inutiles
# (moins de logiciels = moins de failles possibles).
FROM python:3.12-slim

# Dossier de travail dans le conteneur : toutes les commandes suivantes s'exécutent ici.
WORKDIR /app

# On copie D'ABORD la liste des dépendances, seule, puis on les installe.
# Avantage : si seul ton code change, Docker réutilise cette étape déjà faite (plus rapide).
COPY requirements.txt .
# --no-cache-dir : on ne garde pas les fichiers téléchargés, l'image reste petite.
RUN pip install --no-cache-dir -r requirements.txt

# On copie le reste du projet. ATTENTION : le fichier .dockerignore (étape 2)
# décide de ce qui est EXCLU de cette copie (correction F7, point 2).
COPY . .

# On crée un utilisateur normal "app", avec l'identifiant numérique 1000,
# et on lui donne le dossier /app (il doit pouvoir y écrire la base Chroma).
RUN useradd -u 1000 -m app && chown -R 1000 /app

# À partir d'ici, tout tourne SANS les droits administrateur (correction F7, point 1).
# Si un attaquant prend le contrôle de l'API, il n'a que les droits limités de "app".
# On met le numéro (1000) plutôt que le nom : Kubernetes peut ainsi vérifier que ce n'est pas root.
USER 1000

# Aucune clé d'API ici (correction F7, point 3) : la clé sera donnée au démarrage,
# par un secret Kubernetes, jamais écrite dans l'image.

# Commande lancée au démarrage du conteneur.
# --host 0.0.0.0 : accepte les connexions venant de l'extérieur du conteneur.
# --no-server-header : n'annonce plus "server: uvicorn" (correction F2).
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000", "--no-server-header"]