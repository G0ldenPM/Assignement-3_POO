# ============================================================
# liste_chainee.py
# Implémentation de la structure de données liste chaînée
# ============================================================


class Noeud:
    """Représente un élément (nœud) dans une liste chaînée."""

    def __init__(self, valeur):
        self.valeur = valeur       # Donnée stockée dans le nœud
        self.suivant = None        # Pointeur vers le nœud suivant


class ListeChainee:
    """
    Liste chaînée simple avec les opérations fondamentales :
    ajout, suppression, recherche, parcours, taille.
    """

    def __init__(self):
        self.tete = None           # Premier nœud de la liste
        self._taille = 0           # Nombre d'éléments

    # ----------------------------------------------------------
    # Ajout d'un élément en fin de liste
    # ----------------------------------------------------------
    def ajouter(self, valeur):
        nouveau = Noeud(valeur)
        if self.tete is None:
            self.tete = nouveau
        else:
            courant = self.tete
            while courant.suivant is not None:
                courant = courant.suivant
            courant.suivant = nouveau
        self._taille += 1

    # ----------------------------------------------------------
    # Suppression de la première occurrence d'une valeur
    # ----------------------------------------------------------
    def supprimer(self, valeur):
        """
        Supprime la première occurrence de `valeur`.
        Lève une ValueError si l'élément est introuvable.
        """
        if self.tete is None:
            raise ValueError("Impossible de supprimer : la liste est vide.")

        # Cas où l'élément est en tête
        if self.tete.valeur == valeur:
            self.tete = self.tete.suivant
            self._taille -= 1
            return

        courant = self.tete
        while courant.suivant is not None:
            if courant.suivant.valeur == valeur:
                courant.suivant = courant.suivant.suivant
                self._taille -= 1
                return
            courant = courant.suivant

        raise ValueError(f"Élément introuvable dans la liste : {valeur}")

    # ----------------------------------------------------------
    # Recherche linéaire — retourne True si trouvé
    # ----------------------------------------------------------
    def rechercher(self, valeur):
        courant = self.tete
        while courant is not None:
            if courant.valeur == valeur:
                return True
            courant = courant.suivant
        return False

    # ----------------------------------------------------------
    # Parcours — retourne un générateur sur toutes les valeurs
    # ----------------------------------------------------------
    def parcourir(self):
        courant = self.tete
        while courant is not None:
            yield courant.valeur
            courant = courant.suivant

    # ----------------------------------------------------------
    # Taille de la liste
    # ----------------------------------------------------------
    def taille(self):
        return self._taille

    def est_vide(self):
        return self._taille == 0

    def __len__(self):
        return self._taille

    def __iter__(self):
        return self.parcourir()

    def __repr__(self):
        elements = [str(v) for v in self.parcourir()]
        return " -> ".join(elements) if elements else "(liste vide)"
