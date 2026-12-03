import numpy as np
from Nettoyage import nettoyer_texte

# Calcule la similarité cosinus entre deux vecteurs (0 si l'un des deux est nul)
def cosinus(a, b):
    norme = np.linalg.norm(a) * np.linalg.norm(b)
    if norme == 0:
        return 0.0
    return float(np.dot(a, b) / norme)

# Transforme les mots-clés en vecteur sur le vocabulaire, en ignorant les mots inconnus
def vecteur_requete(mots_cles, vocab):
    vecteur = np.zeros(len(vocab))
    for mot in nettoyer_texte(" ".join(mots_cles)).split():
        if mot in vocab:
            vecteur[vocab[mot]["id"]] += 1
    return vecteur