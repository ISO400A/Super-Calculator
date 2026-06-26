# Super Calculator Version1!

import tkinter as tk
from tkinter import ttk, messagebox
import time
import os

historique_calculs = []
compteur_fichier = "compteur_utilisateur.txt"

def lire_compteur():
    try:
        with open(compteur_fichier, "r", encoding="utf-8") as f:
            return int(f.read().strip() or 0)
    except FileNotFoundError:
        return 0
    except ValueError:
        return 0

def sauvegarder_compteur(nombre):
    with open(compteur_fichier, "w", encoding="utf-8") as f:
        f.write(str(nombre))

def ordinal(n):
    if n % 100 in (11, 12, 13):
        return f"{n}ème"
    if n % 10 == 1:
        return f"{n}er"
    return f"{n}ème"

def addition(nombre1, nombre2):
    return nombre1 + nombre2

def soustraction(nombre1, nombre2):
    return nombre1 - nombre2

def multiplication(nombre1, nombre2):
    return nombre1 * nombre2

def division(nombre1, nombre2):
    if nombre2 != 0:
        return nombre1 / nombre2
    else:
        return "Erreur : Division par zéro !"

def effectuer_calcul():
    try:
        n1 = float(entry_nombre1.get())
        n2 = float(entry_nombre2.get())
        operateur = combo_operateur.get()
        
        if operateur == "+":
            res = addition(n1, n2)
        elif operateur == "-":
            res = soustraction(n1, n2)
        elif operateur == "*":
            res = multiplication(n1, n2)
        elif operateur == "/":
            res = division(n1, n2)
        else:
            messagebox.showerror("Erreur", "Opérateur non valide !")
            return
        
        label_resultat.config(text=f"Résultat : {res}")
        historique_calculs.append(f"{n1} {operateur} {n2} = {res}")
        mettre_a_jour_historique()
    except ValueError:
        messagebox.showerror("Erreur", "Veuillez entrer des nombres valides !")

def mettre_a_jour_historique():
    text_historique.config(state=tk.NORMAL)
    text_historique.delete(1.0, tk.END)
    for calc in historique_calculs:
        text_historique.insert(tk.END, calc + "\n")
    text_historique.config(state=tk.DISABLED)

def effacer_historique():
    global historique_calculs
    historique_calculs = []
    mettre_a_jour_historique()
    label_resultat.config(text="Résultat : ")

def ouvrir_apropos():
    # Crée une nouvelle fenêtre
    fenetre_apropos = tk.Toplevel(fenetre)
    fenetre_apropos.title("À propos")
    fenetre_apropos.geometry("400x300")
    fenetre_apropos.resizable(False, False)
    
    # Contenu de la fenêtre À propos
    label_titre_apropos = tk.Label(fenetre_apropos, text="Super Calculator Version1!", font=("Arial", 14, "bold"))
    label_titre_apropos.pack(pady=10)
    
    label_description = tk.Label(fenetre_apropos, text="Cette application est un super calculateur qui vous permet\nd'effectuer des opérations de base (+, -, *, /).\n\nFonctionnalités :\n• Calculs simples\n• Historique des calculs\n• Compteur d'utilisateurs", font=("Arial", 10), justify=tk.LEFT)
    label_description.pack(pady=10, padx=10)
    
    label_createur = tk.Label(fenetre_apropos, text="Créateur : Iso400a", font=("Arial", 10, "italic"))
    label_createur.pack(pady=10)
    
    label_version = tk.Label(fenetre_apropos, text="Version : 1.0", font=("Arial", 10))
    label_version.pack(pady=5)
    
    # Bouton Fermer (ombre simulée via relief et bordure)
    bouton_fermer = tk.Button(fenetre_apropos, text="Fermer", command=fenetre_apropos.destroy, relief=tk.RAISED, bd=3, bg="#f7f7f7", activebackground="#eaeaea")
    bouton_fermer.pack(pady=10)


# Initialisation de la fenêtre
fenetre = tk.Tk()
fenetre.title("Super Calculator Version1!")
fenetre.geometry("500x600")

# Définir l'icône de la fenêtre
try:
    chemin_script = os.path.dirname(os.path.abspath(__file__))
    chemin_icone = os.path.join(chemin_script, "icon.ico")
    fenetre.iconbitmap(chemin_icone)
except Exception as e:
    print(f"Erreur icône: {e}")  # Pour debug

# En-tête avec date, heure et numéro d'utilisateur
compteur_actuel = lire_compteur() + 1
sauvegarder_compteur(compteur_actuel)

heure = time.strftime("%H:%M:%S")
date = time.strftime("%d/%m/%Y")

label_titre = tk.Label(fenetre, text="Bienvenue dans cette Superbe application !", font=("Arial", 14, "bold"))
label_titre.pack(pady=10)

label_infos = tk.Label(fenetre, text=f"Heure : {heure} | Date : {date} | Vous êtes le {ordinal(compteur_actuel)} utilisateur", font=("Arial", 10))
label_infos.pack(pady=5)

# Créateur de l'application
createur_label = tk.Label(fenetre, text="Créateur : Iso400a", font=("Arial", 10, "italic"))
createur_label.pack(pady=5)

# Frame pour les calculs
frame_calcul = ttk.LabelFrame(fenetre, text="Calculs", padding=10)
frame_calcul.pack(padx=10, pady=10, fill="x")

# Premier nombre
tk.Label(frame_calcul, text="Nombre 1 :").grid(row=0, column=0, sticky="w", pady=5)
entry_nombre1 = ttk.Entry(frame_calcul, width=20)
entry_nombre1.grid(row=0, column=1, pady=5, padx=5)

# Opérateur
tk.Label(frame_calcul, text="Opérateur :").grid(row=1, column=0, sticky="w", pady=5)
combo_operateur = ttk.Combobox(frame_calcul, values=["+", "-", "*", "/"], width=18, state="readonly")
combo_operateur.grid(row=1, column=1, pady=5, padx=5)
combo_operateur.current(0)

# Deuxième nombre
tk.Label(frame_calcul, text="Nombre 2 :").grid(row=2, column=0, sticky="w", pady=5)
entry_nombre2 = ttk.Entry(frame_calcul, width=20)
entry_nombre2.grid(row=2, column=1, pady=5, padx=5)

# Bouton Calculer (ombre simulée via relief et bordure)
bouton_calculer = tk.Button(frame_calcul, text="Calculer", command=effectuer_calcul, relief=tk.RAISED, bd=4, bg="#f7f7f7", activebackground="#eaeaea")
bouton_calculer.grid(row=3, column=0, columnspan=2, pady=10, sticky="ew")

# Label pour le résultat
label_resultat = tk.Label(fenetre, text="Résultat : ", font=("Arial", 12, "bold"), fg="green")
label_resultat.pack(pady=10)

# Frame pour les boutons en bas (restera toujours visible)
frame_boutons = ttk.Frame(fenetre)
frame_boutons.pack(side=tk.BOTTOM, fill=tk.X, padx=10, pady=10)

# Boutons du bas (ombre simulée et soulignement de la 1ère lettre)
# `underline=0` souligne la première lettre de chaque bouton
bouton_effacer = tk.Button(frame_boutons, text="Effacer l'historique", command=effacer_historique, relief=tk.RAISED, bd=3, bg="#f7f7f7", activebackground="#eaeaea", underline=0)
bouton_effacer.pack(side=tk.LEFT, padx=5)

bouton_apropos = tk.Button(frame_boutons, text="À propos", command=ouvrir_apropos, relief=tk.RAISED, bd=3, bg="#f7f7f7", activebackground="#eaeaea", underline=0)
bouton_apropos.pack(side=tk.LEFT, padx=5)

bouton_quitter = tk.Button(frame_boutons, text="Quitter", command=fenetre.quit, relief=tk.RAISED, bd=3, bg="#f7f7f7", activebackground="#eaeaea", underline=0)
bouton_quitter.pack(side=tk.LEFT, padx=5)

# Frame pour l'historique
frame_historique = ttk.LabelFrame(fenetre, text="Historique des calculs", padding=10)
frame_historique.pack(padx=10, pady=10, fill="both", expand=True)

text_historique = tk.Text(frame_historique, height=10, width=50, state=tk.DISABLED)
text_historique.pack(side=tk.LEFT, fill="both", expand=True)

scrollbar = ttk.Scrollbar(frame_historique, orient=tk.VERTICAL, command=text_historique.yview)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
text_historique.config(yscrollcommand=scrollbar.set)

fenetre.mainloop()
