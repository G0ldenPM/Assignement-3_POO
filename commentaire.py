# ============================================================
# commentaire.py
# Classe représentant un commentaire sur un post
# ============================================================

from datetime import datetime


class Commentaire:
    """Représente un commentaire laissé sur une publication."""

    def __init__(self, contenu: str, auteur: str):
        """
        :param contenu: Texte du commentaire (non vide)
        :param auteur:  Nom de l'auteur (non vide)
        """
        # --- Validation des entrées ---
        if not contenu or not contenu.strip():
            raise ValueError("Le contenu d'un commentaire ne peut pas être vide.")
        if not auteur or not auteur.strip():
            raise ValueError("L'auteur d'un commentaire ne peut pas être vide.")

        self.contenu = contenu.strip()
        self.auteur = auteur.strip()
        self.date = datetime.now()     # Date/heure de création automatique

    # ----------------------------------------------------------
    # Affichage lisible d'un commentaire
    # ----------------------------------------------------------
    def afficher(self):
        date_formatee = self.date.strftime("%d/%m/%Y à %H:%M")
        print(f"  💬 [{self.auteur} — {date_formatee}] : {self.contenu}")

    def __str__(self):
        date_formatee = self.date.strftime("%d/%m/%Y à %H:%M")
        return f"[{self.auteur} — {date_formatee}] : {self.contenu}"

    def __repr__(self):
        return f"Commentaire(auteur={self.auteur!r}, contenu={self.contenu!r})"

    def __eq__(self, autre):
        """Égalité basée sur le contenu + auteur + date (pour la suppression dans la liste chaînée)."""
        if not isinstance(autre, Commentaire):
            return False
        return (self.contenu == autre.contenu
                and self.auteur == autre.auteur
                and self.date == autre.date)
