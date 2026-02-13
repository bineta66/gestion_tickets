def saisie_description(prompt):
    while True:
        description = input(f"{prompt}: ").strip()

        if len(description) == 0:
            print("Erreur : la description ne peut pas être vide.")
            continue

        if all(c.isalpha() or c.isspace() for c in description):
            return description.capitalize()
        else:
            print("Erreur : ne doit contenir que des lettres et des espaces.")



def saisie(prompt):
    while True:
        titre = input(f"{prompt}: ").strip()

        if len(titre) == 0:
            print("Erreur : la description ne peut pas être vide.")
            continue

        if all(c.isalpha() or c.isspace() for c in titre):
            return titre.capitalize()
        else:
            print("Erreur : ne doit contenir que des lettres et des espaces.")

def saisie_nom(prompt):
    while True:
        nom= input(f"{prompt}: ").strip()
        if nom.isalpha():
            return nom.capitalize()
        else:
            print("Erreur : doit contenir uniquement des lettres.")


