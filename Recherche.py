import numpy as np
from Nettoyage import nettoyer_texte
from scipy.sparse import csr_matrix, diags
import pandas as pd


# Calcule la matrice TF-IDF : chaque TF est multiplié par log(N / nombre de documents contenant le mot)
def calculer_tfidf(mat_TF, vocab):
    n_docs = mat_TF.shape[0]
    idf = np.zeros(len(vocab))
    for mot, info in vocab.items():
        idf[info["id"]] = np.log(n_docs / info["nb_docs"])
    return csr_matrix(mat_TF @ diags(idf))


# Transforme les mots-clés en vecteur sur le vocabulaire, en ignorant les mots inconnus
def vecteur_requete(mots_cles, vocab):
    vecteur = np.zeros(len(vocab))
    for mot in nettoyer_texte(" ".join(mots_cles)).split():
        if mot in vocab:
            vecteur[vocab[mot]["id"]] += 1
    return vecteur


# Calcule la similarité cosinus entre deux vecteurs (0 si l'un des deux est nul)
def cosinus(a, b):
    norme = np.linalg.norm(a) * np.linalg.norm(b)
    if norme == 0:
        return 0.0
    return float(np.dot(a, b) / norme)


# Renvoie les n documents les plus proches de la requête, triés par score décroissant
def rechercher(mots_cles, n, mat_TFxIDF, vocab, corpus):
    requete = vecteur_requete(mots_cles, vocab)
    scores = [cosinus(requete, mat_TFxIDF[i].toarray().ravel())
              for i in range(mat_TFxIDF.shape[0])]
    meilleurs = sorted(enumerate(scores), key=lambda x: x[1], reverse=True)[:n]

    lignes = []
    for i, score in meilleurs:
        doc = corpus.id2doc[i]
        lignes.append({"titre": doc.titre, "auteur": doc.auteur,
                       "date": doc.date, "url": doc.url,
                       "score": round(score, 3)})
    return pd.DataFrame(lignes)