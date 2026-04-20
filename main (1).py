# ============================================================
# main.py
# Point d'entrée de l'application Réseau Social
# ============================================================

import tkinter as tk
from interface import ApplicationReseauSocial


def main():
    racine = tk.Tk()
    app = ApplicationReseauSocial(racine)
    racine.mainloop()


if __name__ == "__main__":
    main()
