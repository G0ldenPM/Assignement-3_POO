# ============================================================
# post.py
# Classe représentant une publication dans le réseau social
# ============================================================

from datetime import datetime
from liste_chainee import ListeChainee
from commentaire import Commentaire


class Post:
    """Représente une publication créée par un utilisateur."""

    # Compteur global pour générer des identifiants uniques
    _compteur_id = 0

    def __init__(self, contenu: str, auteur: str):
        """
        :param contenu: Texte de la publication (non vide)
        :param auteur:  Nom de l'auteur (non vide)
        """
        # --- Validation ---
        if not contenu or not contenu.strip():
            raise ValueError("Le contenu d'un post ne peut pas être vide.")
        if not auteur or not auteur.strip():
            raise ValueError("L'auteur d'un post ne peut pas être vide.")

        Post._compteur_id += 1
        self.id_post = Post._compteur_id          # Identifiant unique
        self.contenu = contenu.strip()
        self.auteur = auteur.strip()
        self.date = datetime.now()                # Date de publication
        self.nb_likes = 0                         # Compteur de likes
        self.commentaires = ListeChainee()        # Liste chaînée de Commentaire

    # ----------------------------------------------------------
    # Ajouter un like
    # ----------------------------------------------------------
    def ajouter_like(self):
        self.nb_likes += 1

    # ----------------------------------------------------------
    # Ajouter un commentaire
    # ----------------------------------------------------------
    def ajouter_commentaire(self, contenu: str, auteur: str):
        """
        Crée un objet Commentaire et l'ajoute à la liste chaînée.
        Lève ValueError si contenu ou auteur est vide.
        """
        nouveau_commentaire = Commentaire(contenu, auteur)   # validation dans Commentaire
        self.commentaires.ajouter(nouveau_commentaire)

    # ----------------------------------------------------------
    # Afficher le post
    # ----------------------------------------------------------
    def afficher(self):
        date_formatee = self.date.strftime("%d/%m/%Y à %H:%M")
        print(f"┌─ Post #{self.id_post} ─────────────────────────────")
        print(f"│ ✍️  Auteur  : {self.auteur}")
        print(f"│ 📅 Date    : {date_formatee}")
        print(f"│ 👍 Likes   : {self.nb_likes}")
        print(f"│ 📝 Contenu :")
        print(f"│   {self.contenu}")
        print(f"│ 💬 Commentaires ({self.commentaires.taille()}) :")
        if self.commentaires.est_vide():
            print("│   (aucun commentaire)")
        else:
            for commentaire in self.commentaires.parcourir():
                print(f"│   {commentaire}")
        print("└────────────────────────────────────────────")

    # ----------------------------------------------------------
    # Afficher uniquement les commentaires
    # ----------------------------------------------------------
    def afficher_commentaires(self):
        print(f"\n── Commentaires du post #{self.id_post} ({self.commentaires.taille()}) ──")
        if self.commentaires.est_vide():
            print("  (aucun commentaire pour ce post)")
        else:
            for commentaire in self.commentaires.parcourir():
                commentaire.afficher()

    def __str__(self):
        date_formatee = self.date.strftime("%d/%m/%Y à %H:%M")
        return (f"Post #{self.id_post} par {self.auteur} "
                f"le {date_formatee} — {self.nb_likes} like(s)")

    def __repr__(self):
        return f"Post(id={self.id_post}, auteur={self.auteur!r})"

    def __eq__(self, autre):
        if not isinstance(autre, Post):
            return False
        return self.id_post == autre.id_post
