# ============================================================
# interface.py
# Interface graphique tkinter pour le réseau social
# ============================================================

import tkinter as tk
from tkinter import ttk, messagebox, simpledialog

from utilisateur import Utilisateur
from post import Post


# ── Palette de couleurs ──────────────────────────────────────
COULEUR_FOND        = "#1a1a2e"
COULEUR_PANNEAU     = "#16213e"
COULEUR_ACCENT      = "#0f3460"
COULEUR_BOUTON      = "#e94560"
COULEUR_BOUTON_TEXTE= "#ffffff"
COULEUR_TEXTE       = "#eaeaea"
COULEUR_TEXTE_DIM   = "#a0a0b0"
COULEUR_ENTREE      = "#0d2137"
COULEUR_BORDURE     = "#0f3460"
COULEUR_LIKE        = "#f5a623"
COULEUR_SUCCES      = "#4caf50"

POLICE_TITRE  = ("Helvetica", 13, "bold")
POLICE_NORMAL = ("Helvetica", 10)
POLICE_PETIT  = ("Helvetica", 9)
POLICE_MONO   = ("Courier", 9)


class ApplicationReseauSocial:
    """Fenêtre principale de l'application."""

    def __init__(self, racine: tk.Tk):
        self.racine = racine
        self.racine.title("Réseau Social — TP POO")
        self.racine.geometry("950x680")
        self.racine.configure(bg=COULEUR_FOND)
        self.racine.resizable(True, True)

        # Données en mémoire
        self.utilisateurs: dict[int, Utilisateur] = {}   # id -> Utilisateur
        self.utilisateur_courant: Utilisateur | None = None

        self._construire_interface()

    # ──────────────────────────────────────────────────────────
    # Construction de l'interface
    # ──────────────────────────────────────────────────────────
    def _construire_interface(self):
        # ── Barre de titre ──
        barre_titre = tk.Frame(self.racine, bg=COULEUR_ACCENT, pady=8)
        barre_titre.pack(fill=tk.X)
        tk.Label(
            barre_titre, text="🌐  Réseau Social",
            font=("Helvetica", 16, "bold"),
            bg=COULEUR_ACCENT, fg=COULEUR_TEXTE
        ).pack(side=tk.LEFT, padx=16)

        self.label_utilisateur_courant = tk.Label(
            barre_titre, text="Aucun utilisateur sélectionné",
            font=POLICE_NORMAL, bg=COULEUR_ACCENT, fg=COULEUR_TEXTE_DIM
        )
        self.label_utilisateur_courant.pack(side=tk.RIGHT, padx=16)

        # ── Zone principale (panneau gauche + droite) ──
        zone_principale = tk.Frame(self.racine, bg=COULEUR_FOND)
        zone_principale.pack(fill=tk.BOTH, expand=True, padx=8, pady=8)

        self._construire_panneau_gauche(zone_principale)
        self._construire_panneau_droit(zone_principale)

        # ── Barre d'état ──
        self.barre_etat = tk.Label(
            self.racine, text="Prêt.",
            font=POLICE_PETIT, bg=COULEUR_ACCENT,
            fg=COULEUR_TEXTE_DIM, anchor="w", padx=8
        )
        self.barre_etat.pack(fill=tk.X, side=tk.BOTTOM)

    # ── Panneau gauche : gestion des utilisateurs ──
    def _construire_panneau_gauche(self, parent):
        cadre = tk.Frame(parent, bg=COULEUR_PANNEAU, width=230,
                         relief=tk.FLAT, bd=0)
        cadre.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 6))
        cadre.pack_propagate(False)

        tk.Label(cadre, text="👥 Utilisateurs",
                 font=POLICE_TITRE, bg=COULEUR_PANNEAU,
                 fg=COULEUR_TEXTE).pack(pady=(10, 4))

        # Champ + bouton créer
        cadre_creation = tk.Frame(cadre, bg=COULEUR_PANNEAU)
        cadre_creation.pack(fill=tk.X, padx=8, pady=4)

        self.entree_nom_utilisateur = tk.Entry(
            cadre_creation, font=POLICE_NORMAL,
            bg=COULEUR_ENTREE, fg=COULEUR_TEXTE,
            insertbackground=COULEUR_TEXTE, relief=tk.FLAT, bd=4
        )
        self.entree_nom_utilisateur.pack(fill=tk.X, pady=(0, 4))
        self.entree_nom_utilisateur.insert(0, "Nom de l'utilisateur")
        self.entree_nom_utilisateur.bind("<FocusIn>", self._effacer_placeholder_utilisateur)

        tk.Button(
            cadre_creation, text="+ Créer utilisateur",
            command=self._creer_utilisateur,
            bg=COULEUR_BOUTON, fg=COULEUR_BOUTON_TEXTE,
            font=POLICE_NORMAL, relief=tk.FLAT, cursor="hand2", pady=4
        ).pack(fill=tk.X)

        # Liste des utilisateurs
        tk.Label(cadre, text="Sélectionner :", font=POLICE_PETIT,
                 bg=COULEUR_PANNEAU, fg=COULEUR_TEXTE_DIM).pack(anchor="w", padx=8)

        cadre_liste = tk.Frame(cadre, bg=COULEUR_PANNEAU)
        cadre_liste.pack(fill=tk.BOTH, expand=True, padx=8, pady=4)

        scrollbar = tk.Scrollbar(cadre_liste)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.liste_utilisateurs = tk.Listbox(
            cadre_liste, font=POLICE_NORMAL,
            bg=COULEUR_ENTREE, fg=COULEUR_TEXTE,
            selectbackground=COULEUR_BOUTON,
            selectforeground=COULEUR_BOUTON_TEXTE,
            relief=tk.FLAT, bd=0,
            yscrollcommand=scrollbar.set
        )
        self.liste_utilisateurs.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.liste_utilisateurs.yview)
        self.liste_utilisateurs.bind("<<ListboxSelect>>", self._selectionner_utilisateur)

        # Bouton sélectionner comme courant
        tk.Button(
            cadre, text="✔ Définir comme actif",
            command=self._definir_utilisateur_courant,
            bg=COULEUR_ACCENT, fg=COULEUR_TEXTE,
            font=POLICE_PETIT, relief=tk.FLAT, cursor="hand2", pady=3
        ).pack(fill=tk.X, padx=8, pady=(0, 4))

        # Gestion des amis
        tk.Label(cadre, text="── Amis ──", font=POLICE_PETIT,
                 bg=COULEUR_PANNEAU, fg=COULEUR_TEXTE_DIM).pack()

        cadre_amis = tk.Frame(cadre, bg=COULEUR_PANNEAU)
        cadre_amis.pack(fill=tk.X, padx=8, pady=2)

        tk.Button(
            cadre_amis, text="+ Ajouter ami",
            command=self._ajouter_ami,
            bg=COULEUR_SUCCES, fg=COULEUR_BOUTON_TEXTE,
            font=POLICE_PETIT, relief=tk.FLAT, cursor="hand2", pady=3
        ).pack(fill=tk.X, pady=2)

        tk.Button(
            cadre_amis, text="− Supprimer ami",
            command=self._supprimer_ami,
            bg="#c0392b", fg=COULEUR_BOUTON_TEXTE,
            font=POLICE_PETIT, relief=tk.FLAT, cursor="hand2", pady=3
        ).pack(fill=tk.X, pady=2)

        tk.Button(
            cadre_amis, text="👀 Voir amis",
            command=self._voir_amis,
            bg=COULEUR_ACCENT, fg=COULEUR_TEXTE,
            font=POLICE_PETIT, relief=tk.FLAT, cursor="hand2", pady=3
        ).pack(fill=tk.X, pady=2)

    # ── Panneau droit : publications ──
    def _construire_panneau_droit(self, parent):
        cadre = tk.Frame(parent, bg=COULEUR_PANNEAU)
        cadre.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        # Onglets
        style = ttk.Style()
        style.theme_use("default")
        style.configure("TNotebook",
                        background=COULEUR_PANNEAU, borderwidth=0)
        style.configure("TNotebook.Tab",
                        background=COULEUR_ACCENT, foreground=COULEUR_TEXTE,
                        padding=[10, 4], font=POLICE_NORMAL)
        style.map("TNotebook.Tab",
                  background=[("selected", COULEUR_BOUTON)],
                  foreground=[("selected", COULEUR_BOUTON_TEXTE)])

        self.onglets = ttk.Notebook(cadre)
        self.onglets.pack(fill=tk.BOTH, expand=True)

        # Onglet : Fil d'actualité / Publications
        self.onglet_posts = tk.Frame(self.onglets, bg=COULEUR_FOND)
        self.onglets.add(self.onglet_posts, text="📰 Publications")
        self._construire_onglet_posts(self.onglet_posts)

        # Onglet : Nouveau post
        self.onglet_nouveau_post = tk.Frame(self.onglets, bg=COULEUR_FOND)
        self.onglets.add(self.onglet_nouveau_post, text="✏️ Nouveau post")
        self._construire_onglet_nouveau_post(self.onglet_nouveau_post)

    # ── Onglet Publications ──
    def _construire_onglet_posts(self, parent):
        barre_outils = tk.Frame(parent, bg=COULEUR_PANNEAU, pady=4)
        barre_outils.pack(fill=tk.X, padx=4)

        tk.Button(
            barre_outils, text="🔄 Rafraîchir",
            command=self._rafraichir_posts,
            bg=COULEUR_ACCENT, fg=COULEUR_TEXTE,
            font=POLICE_PETIT, relief=tk.FLAT, cursor="hand2", padx=8
        ).pack(side=tk.LEFT, padx=4)

        tk.Label(barre_outils,
                 text="Cliquez sur un post pour l'actions (like, commenter…)",
                 font=POLICE_PETIT, bg=COULEUR_PANNEAU, fg=COULEUR_TEXTE_DIM
                 ).pack(side=tk.LEFT, padx=8)

        # Zone scrollable des posts
        cadre_scroll = tk.Frame(parent, bg=COULEUR_FOND)
        cadre_scroll.pack(fill=tk.BOTH, expand=True, padx=4, pady=4)

        scrollbar_v = tk.Scrollbar(cadre_scroll, orient=tk.VERTICAL)
        scrollbar_v.pack(side=tk.RIGHT, fill=tk.Y)

        self.canvas_posts = tk.Canvas(
            cadre_scroll, bg=COULEUR_FOND,
            yscrollcommand=scrollbar_v.set,
            highlightthickness=0
        )
        self.canvas_posts.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar_v.config(command=self.canvas_posts.yview)

        self.cadre_posts_interieur = tk.Frame(self.canvas_posts, bg=COULEUR_FOND)
        self.canvas_posts.create_window(
            (0, 0), window=self.cadre_posts_interieur, anchor="nw"
        )
        self.cadre_posts_interieur.bind(
            "<Configure>",
            lambda e: self.canvas_posts.configure(
                scrollregion=self.canvas_posts.bbox("all")
            )
        )

    # ── Onglet Nouveau post ──
    def _construire_onglet_nouveau_post(self, parent):
        tk.Label(
            parent, text="Rédiger une publication",
            font=POLICE_TITRE, bg=COULEUR_FOND, fg=COULEUR_TEXTE
        ).pack(pady=(16, 4))

        self.zone_texte_post = tk.Text(
            parent, font=POLICE_NORMAL, height=8,
            bg=COULEUR_ENTREE, fg=COULEUR_TEXTE,
            insertbackground=COULEUR_TEXTE,
            relief=tk.FLAT, bd=8, wrap=tk.WORD
        )
        self.zone_texte_post.pack(fill=tk.X, padx=16, pady=8)

        tk.Button(
            parent, text="📤 Publier",
            command=self._publier_post,
            bg=COULEUR_BOUTON, fg=COULEUR_BOUTON_TEXTE,
            font=POLICE_TITRE, relief=tk.FLAT, cursor="hand2", pady=6
        ).pack(padx=16, pady=4)

    # ──────────────────────────────────────────────────────────
    # Actions utilisateurs
    # ──────────────────────────────────────────────────────────
    def _effacer_placeholder_utilisateur(self, event):
        if self.entree_nom_utilisateur.get() == "Nom de l'utilisateur":
            self.entree_nom_utilisateur.delete(0, tk.END)

    def _creer_utilisateur(self):
        nom = self.entree_nom_utilisateur.get().strip()
        if not nom or nom == "Nom de l'utilisateur":
            messagebox.showwarning("Champ vide", "Veuillez saisir un nom.")
            return
        try:
            utilisateur = Utilisateur(nom)
            self.utilisateurs[utilisateur.id_utilisateur] = utilisateur
            self.liste_utilisateurs.insert(
                tk.END, f"#{utilisateur.id_utilisateur} {utilisateur.nom}"
            )
            self.entree_nom_utilisateur.delete(0, tk.END)
            self._mettre_a_jour_etat(f"Utilisateur '{nom}' créé avec succès.")
        except ValueError as e:
            messagebox.showerror("Erreur", str(e))

    def _selectionner_utilisateur(self, event):
        """Met en évidence l'utilisateur sélectionné dans la liste."""
        selection = self.liste_utilisateurs.curselection()
        if selection:
            texte = self.liste_utilisateurs.get(selection[0])
            self._mettre_a_jour_etat(f"Sélectionné : {texte}")

    def _definir_utilisateur_courant(self):
        """Définit l'utilisateur sélectionné comme utilisateur actif."""
        selection = self.liste_utilisateurs.curselection()
        if not selection:
            messagebox.showinfo("Sélection", "Veuillez sélectionner un utilisateur dans la liste.")
            return
        texte = self.liste_utilisateurs.get(selection[0])
        id_str = texte.split()[0].lstrip("#")
        utilisateur = self.utilisateurs.get(int(id_str))
        if utilisateur:
            self.utilisateur_courant = utilisateur
            self.label_utilisateur_courant.config(
                text=f"👤 Actif : {utilisateur.nom}",
                fg=COULEUR_LIKE
            )
            self._rafraichir_posts()
            self._mettre_a_jour_etat(f"Utilisateur actif : {utilisateur.nom}")

    def _ajouter_ami(self):
        if not self._verifier_utilisateur_courant():
            return
        # Proposer la liste des utilisateurs disponibles
        autres = [u for u in self.utilisateurs.values()
                  if u.id_utilisateur != self.utilisateur_courant.id_utilisateur]
        if not autres:
            messagebox.showinfo("Aucun utilisateur",
                                "Il n'y a aucun autre utilisateur disponible.")
            return
        choix = self._fenetre_choix_utilisateur(
            "Ajouter un ami",
            f"Ajouter un ami à {self.utilisateur_courant.nom} :",
            autres
        )
        if choix:
            try:
                self.utilisateur_courant.ajouter_ami(choix)
                messagebox.showinfo("Succès",
                                    f"{choix.nom} ajouté comme ami de {self.utilisateur_courant.nom}.")
                self._mettre_a_jour_etat(f"Ami ajouté : {choix.nom}")
            except (ValueError, TypeError) as e:
                messagebox.showerror("Erreur", str(e))

    def _supprimer_ami(self):
        if not self._verifier_utilisateur_courant():
            return
        amis = list(self.utilisateur_courant.amis.parcourir())
        if not amis:
            messagebox.showinfo("Aucun ami", "Cet utilisateur n'a aucun ami.")
            return
        choix = self._fenetre_choix_utilisateur(
            "Supprimer un ami",
            f"Supprimer un ami de {self.utilisateur_courant.nom} :",
            amis
        )
        if choix:
            try:
                self.utilisateur_courant.supprimer_ami(choix)
                messagebox.showinfo("Succès",
                                    f"{choix.nom} supprimé de la liste d'amis.")
                self._mettre_a_jour_etat(f"Ami supprimé : {choix.nom}")
            except (ValueError, TypeError) as e:
                messagebox.showerror("Erreur", str(e))

    def _voir_amis(self):
        if not self._verifier_utilisateur_courant():
            return
        fenetre = tk.Toplevel(self.racine)
        fenetre.title(f"Amis de {self.utilisateur_courant.nom}")
        fenetre.configure(bg=COULEUR_FOND)
        fenetre.geometry("320x300")

        tk.Label(fenetre,
                 text=f"👥 Amis de {self.utilisateur_courant.nom}",
                 font=POLICE_TITRE, bg=COULEUR_FOND, fg=COULEUR_TEXTE
                 ).pack(pady=8)

        if self.utilisateur_courant.amis.est_vide():
            tk.Label(fenetre, text="(aucun ami)",
                     font=POLICE_NORMAL, bg=COULEUR_FOND,
                     fg=COULEUR_TEXTE_DIM).pack()
        else:
            for ami in self.utilisateur_courant.amis.parcourir():
                tk.Label(
                    fenetre,
                    text=f"  👤 {ami.nom}  (ID : {ami.id_utilisateur})",
                    font=POLICE_NORMAL, bg=COULEUR_FOND, fg=COULEUR_TEXTE,
                    anchor="w"
                ).pack(fill=tk.X, padx=16, pady=2)

    # ──────────────────────────────────────────────────────────
    # Actions sur les posts
    # ──────────────────────────────────────────────────────────
    def _publier_post(self):
        if not self._verifier_utilisateur_courant():
            return
        contenu = self.zone_texte_post.get("1.0", tk.END).strip()
        if not contenu:
            messagebox.showwarning("Contenu vide",
                                   "Le contenu d'un post ne peut pas être vide.")
            return
        try:
            self.utilisateur_courant.publier_post(contenu)
            self.zone_texte_post.delete("1.0", tk.END)
            self._rafraichir_posts()
            self.onglets.select(0)
            self._mettre_a_jour_etat("Post publié avec succès.")
        except ValueError as e:
            messagebox.showerror("Erreur", str(e))

    def _rafraichir_posts(self):
        """Recharge l'affichage des posts de l'utilisateur courant."""
        # Nettoyer le cadre intérieur
        for widget in self.cadre_posts_interieur.winfo_children():
            widget.destroy()

        if not self.utilisateur_courant:
            tk.Label(
                self.cadre_posts_interieur,
                text="Sélectionnez un utilisateur actif pour voir ses publications.",
                font=POLICE_NORMAL, bg=COULEUR_FOND, fg=COULEUR_TEXTE_DIM
            ).pack(pady=20)
            return

        if self.utilisateur_courant.posts.est_vide():
            tk.Label(
                self.cadre_posts_interieur,
                text=f"{self.utilisateur_courant.nom} n'a aucune publication.",
                font=POLICE_NORMAL, bg=COULEUR_FOND, fg=COULEUR_TEXTE_DIM
            ).pack(pady=20)
            return

        for post in self.utilisateur_courant.posts.parcourir():
            self._creer_carte_post(self.cadre_posts_interieur, post)

    def _creer_carte_post(self, parent, post: Post):
        """Crée un widget carte pour afficher un post."""
        carte = tk.Frame(
            parent, bg=COULEUR_PANNEAU,
            relief=tk.FLAT, bd=0,
            highlightbackground=COULEUR_BORDURE,
            highlightthickness=1
        )
        carte.pack(fill=tk.X, padx=8, pady=5, ipadx=8, ipady=6)

        date_formatee = post.date.strftime("%d/%m/%Y à %H:%M")

        # En-tête du post
        entete = tk.Frame(carte, bg=COULEUR_PANNEAU)
        entete.pack(fill=tk.X)

        tk.Label(
            entete,
            text=f"✍️  {post.auteur}",
            font=POLICE_TITRE, bg=COULEUR_PANNEAU, fg=COULEUR_TEXTE
        ).pack(side=tk.LEFT)

        tk.Label(
            entete,
            text=f"🕐 {date_formatee}",
            font=POLICE_PETIT, bg=COULEUR_PANNEAU, fg=COULEUR_TEXTE_DIM
        ).pack(side=tk.RIGHT)

        # Contenu
        tk.Label(
            carte, text=post.contenu,
            font=POLICE_NORMAL, bg=COULEUR_PANNEAU, fg=COULEUR_TEXTE,
            justify=tk.LEFT, wraplength=560, anchor="w"
        ).pack(fill=tk.X, pady=(4, 6))

        # Barre d'actions
        barre_actions = tk.Frame(carte, bg=COULEUR_PANNEAU)
        barre_actions.pack(fill=tk.X)

        label_likes = tk.Label(
            barre_actions,
            text=f"👍 {post.nb_likes}",
            font=POLICE_NORMAL, bg=COULEUR_PANNEAU, fg=COULEUR_LIKE
        )
        label_likes.pack(side=tk.LEFT, padx=(0, 8))

        label_commentaires = tk.Label(
            barre_actions,
            text=f"💬 {post.commentaires.taille()}",
            font=POLICE_NORMAL, bg=COULEUR_PANNEAU, fg=COULEUR_TEXTE_DIM
        )
        label_commentaires.pack(side=tk.LEFT, padx=(0, 12))

        def liker():
            self.utilisateur_courant.liker_post(post)
            label_likes.config(text=f"👍 {post.nb_likes}")
            self._mettre_a_jour_etat(f"Post #{post.id_post} liké.")

        tk.Button(
            barre_actions, text="👍 Liker",
            command=liker,
            bg=COULEUR_LIKE, fg="#000000",
            font=POLICE_PETIT, relief=tk.FLAT, cursor="hand2", padx=6
        ).pack(side=tk.LEFT, padx=2)

        def commenter():
            self._commenter_post(post, label_commentaires)

        tk.Button(
            barre_actions, text="💬 Commenter",
            command=commenter,
            bg=COULEUR_ACCENT, fg=COULEUR_TEXTE,
            font=POLICE_PETIT, relief=tk.FLAT, cursor="hand2", padx=6
        ).pack(side=tk.LEFT, padx=2)

        def voir_commentaires():
            self._voir_commentaires(post)

        tk.Button(
            barre_actions, text="👁 Voir commentaires",
            command=voir_commentaires,
            bg=COULEUR_PANNEAU, fg=COULEUR_TEXTE_DIM,
            font=POLICE_PETIT, relief=tk.FLAT, cursor="hand2", padx=6
        ).pack(side=tk.LEFT, padx=2)

    def _commenter_post(self, post: Post, label_compteur: tk.Label):
        if not self._verifier_utilisateur_courant():
            return
        contenu = simpledialog.askstring(
            "Commenter",
            f"Votre commentaire sur le post #{post.id_post} :",
            parent=self.racine
        )
        if contenu and contenu.strip():
            try:
                self.utilisateur_courant.commenter_post(post, contenu)
                label_compteur.config(text=f"💬 {post.commentaires.taille()}")
                self._mettre_a_jour_etat("Commentaire ajouté.")
            except ValueError as e:
                messagebox.showerror("Erreur", str(e))
        elif contenu is not None:
            messagebox.showwarning("Contenu vide",
                                   "Un commentaire ne peut pas être vide.")

    def _voir_commentaires(self, post: Post):
        fenetre = tk.Toplevel(self.racine)
        fenetre.title(f"Commentaires — Post #{post.id_post}")
        fenetre.configure(bg=COULEUR_FOND)
        fenetre.geometry("420x350")

        tk.Label(
            fenetre,
            text=f"💬 Commentaires du post #{post.id_post}",
            font=POLICE_TITRE, bg=COULEUR_FOND, fg=COULEUR_TEXTE
        ).pack(pady=8)

        tk.Label(
            fenetre, text=f"« {post.contenu[:80]}{'…' if len(post.contenu) > 80 else ''} »",
            font=POLICE_PETIT, bg=COULEUR_FOND, fg=COULEUR_TEXTE_DIM,
            wraplength=380, justify=tk.CENTER
        ).pack(padx=12)

        ttk.Separator(fenetre).pack(fill=tk.X, padx=12, pady=6)

        cadre_scroll = tk.Frame(fenetre, bg=COULEUR_FOND)
        cadre_scroll.pack(fill=tk.BOTH, expand=True, padx=8)

        scrollbar = tk.Scrollbar(cadre_scroll)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        zone = tk.Text(
            cadre_scroll, font=POLICE_NORMAL,
            bg=COULEUR_ENTREE, fg=COULEUR_TEXTE,
            state=tk.DISABLED, relief=tk.FLAT, bd=4,
            yscrollcommand=scrollbar.set
        )
        zone.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=zone.yview)

        zone.config(state=tk.NORMAL)
        if post.commentaires.est_vide():
            zone.insert(tk.END, "(aucun commentaire)")
        else:
            for commentaire in post.commentaires.parcourir():
                zone.insert(tk.END, f"{commentaire}\n\n")
        zone.config(state=tk.DISABLED)

    # ──────────────────────────────────────────────────────────
    # Utilitaires
    # ──────────────────────────────────────────────────────────
    def _verifier_utilisateur_courant(self) -> bool:
        if self.utilisateur_courant is None:
            messagebox.showinfo(
                "Utilisateur non défini",
                "Veuillez d'abord sélectionner un utilisateur actif."
            )
            return False
        return True

    def _mettre_a_jour_etat(self, message: str):
        self.barre_etat.config(text=message)

    def _fenetre_choix_utilisateur(self, titre: str, message: str,
                                   liste_utilisateurs: list) -> "Utilisateur | None":
        """Ouvre une fenêtre de sélection et retourne l'utilisateur choisi."""
        fenetre = tk.Toplevel(self.racine)
        fenetre.title(titre)
        fenetre.configure(bg=COULEUR_FOND)
        fenetre.geometry("260x300")
        fenetre.grab_set()

        tk.Label(fenetre, text=message, font=POLICE_NORMAL,
                 bg=COULEUR_FOND, fg=COULEUR_TEXTE, wraplength=240).pack(pady=8)

        listbox = tk.Listbox(
            fenetre, font=POLICE_NORMAL,
            bg=COULEUR_ENTREE, fg=COULEUR_TEXTE,
            selectbackground=COULEUR_BOUTON,
            selectforeground=COULEUR_BOUTON_TEXTE,
            relief=tk.FLAT, bd=0
        )
        listbox.pack(fill=tk.BOTH, expand=True, padx=12, pady=4)

        for u in liste_utilisateurs:
            listbox.insert(tk.END, f"#{u.id_utilisateur} {u.nom}")

        resultat = [None]

        def confirmer():
            selection = listbox.curselection()
            if selection:
                resultat[0] = liste_utilisateurs[selection[0]]
                fenetre.destroy()
            else:
                messagebox.showinfo("Sélection", "Choisissez un utilisateur.",
                                    parent=fenetre)

        tk.Button(
            fenetre, text="Confirmer",
            command=confirmer,
            bg=COULEUR_BOUTON, fg=COULEUR_BOUTON_TEXTE,
            font=POLICE_NORMAL, relief=tk.FLAT, cursor="hand2", pady=4
        ).pack(pady=6)

        fenetre.wait_window()
        return resultat[0]
