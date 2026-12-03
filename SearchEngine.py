import pandas as pd
from Recherche import cosinus, vecteur_requete, calculer_tfidf
from Thierno import construire_vocab, construire_mat_TF  # noms à adapter

class SearchEngine:
    # Construit le vocabulaire et les deux matrices dès la création du moteur
    def __init__(self, corpus):
        self.corpus = corpus
        self.vocab = construire_vocab(corpus)
        self.mat_TF = construire_mat_TF(corpus, self.vocab)
        self.mat_TFxIDF = calculer_tfidf(self.mat_TF, self.vocab)

    # Renvoie les n documents les plus proches des mots-clés, sous forme de DataFrame
    def search(self, mots_cles, n):
        requete = vecteur_requete(mots_cles, self.vocab)
        scores = [cosinus(requete, self.mat_TFxIDF[i].toarray().ravel())
                  for i in range(self.mat_TFxIDF.shape[0])]
        meilleurs = sorted(enumerate(scores), key=lambda x: x[1], reverse=True)[:n]

        lignes = []
        for i, score in meilleurs:
            doc = self.corpus.id2doc[i]
            lignes.append({"titre": doc.titre, "auteur": doc.auteur,
                           "date": doc.date, "url": doc.url,
                           "score": round(score, 3)})
        return pd.DataFrame(lignes)