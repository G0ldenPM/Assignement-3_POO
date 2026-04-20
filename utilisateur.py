# ============================================================
# utilisateur.py
# Classe représentant un utilisateur du réseau social
# ============================================================

from liste_chainee import ListeChainee
from post import Post


class Utilisateur:
    """Représente un membre du réseau social."""

    # Compteur global pour générer des identifiants uniques
    _compteur_id = 0

    def __init__(self, nom: str):
        """
        :param nom: Nom de l'utilisateur (non vide)
        """
        if not nom or not nom.strip():
            raise ValueError("Le nom d'un utilisateur ne peut pas être vide.")

        Utilisateur._compteur_id += 1
        self.id_utilisateur = Utilisateur._compteur_id   # Identifiant unique
        self.nom = nom.strip()
        self.posts = ListeChainee()    # Liste chaînée de Post
        self.amis = ListeChainee()     # Liste chaînée d'Utilisateur

    # ----------------------------------------------------------
    # Gestion des amis
    # ----------------------------------------------------------
    def ajouter_ami(self, utilisateur):
        """
        Ajoute un utilisateur à la liste d'amis.
        Lève ValueError si déjà ami ou si on tente de s'ajouter soi-même.
        """
        if not isinstance(utilisateur, Utilisateur):
            raise TypeError("L'argument doit être un Utilisateur.")
        if utilisateur.id_utilisateur == self.id_utilisateur:
            raise ValueError("Un utilisateur ne peut pas s'ajouter lui-même en ami.")
        if self.amis.rechercher(utilisateur):
            raise ValueError(
                f"{utilisateur.nom} est déjà dans la liste d'amis de {self.nom}."
            )
        self.amis.ajouter(utilisateur)

    def supprimer_ami(self, utilisateur):
        """
        Supprime un utilisateur de la liste d'amis.
        Lève ValueError si l'ami est introuvable.
        """
        if not isinstance(utilisateur, Utilisateur):
            raise TypeError("L'argument doit être un Utilisateur.")
        try:
            self.amis.supprimer(utilisateur)
        except ValueError:
            raise ValueError(
                f"{utilisateur.nom} n'est pas dans la liste d'amis de {self.nom}."
            )

    # ----------------------------------------------------------
    # Gestion des publications
    # ----------------------------------------------------------
    def publier_post(self, contenu: str):
        """
        Crée un nouveau Post et l'ajoute à la liste chaînée de posts.
        Lève ValueError si le contenu est vide.
        """
        nouveau_post = Post(contenu, self.nom)   # validation dans Post
        self.posts.ajouter(nouveau_post)
        return nouveau_post

    # ----------------------------------------------------------
    # Liker un post
    # ----------------------------------------------------------
    def liker_post(self, post: Post):
        """Ajoute un like au post donné."""
        if not isinstance(post, Post):
            raise TypeError("L'argument doit être un Post.")
        post.ajouter_like()

    # ----------------------------------------------------------
    # Commenter un post
    # ----------------------------------------------------------
    def commenter_post(self, post: Post, contenu: str):
        """
        Ajoute un commentaire (au nom de cet utilisateur) sur le post donné.
        Lève ValueError si le contenu est vide.
        """
        if not isinstance(post, Post):
            raise TypeError("L'argument doit être un Post.")
        post.ajouter_commentaire(contenu, self.nom)

    # ----------------------------------------------------------
    # Affichage
    # ----------------------------------------------------------
    def afficher_posts(self):
        print(f"\n══ Publications de {self.nom} ({self.posts.taille()}) ══")
        if self.posts.est_vide():
            print("  (aucune publication)")
        else:
            for post in self.posts.parcourir():
                post.afficher()

    def afficher_amis(self):
        print(f"\n══ Amis de {self.nom} ({self.amis.taille()}) ══")
        if self.amis.est_vide():
            print("  (aucun ami)")
        else:
            for ami in self.amis.parcourir():
                print(f"  👤 {ami.nom} (ID: {ami.id_utilisateur})")

    def __str__(self):
        return f"{self.nom} (ID: {self.id_utilisateur})"

    def __repr__(self):
        return f"Utilisateur(id={self.id_utilisateur}, nom={self.nom!r})"

    def __eq__(self, autre):
        if not isinstance(autre, Utilisateur):
            return False
        return self.id_utilisateur == autre.id_utilisateur
