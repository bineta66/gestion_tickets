from Authentification import creer_utilisateur, login 
from tickets import creer_ticket, afficher_tickets_user, afficher_tous_tickets, changer_statut_ticket,modifier_ticket_user,supprimer_ticket_user,afficher_alertes_urgences
def menu_principal():
    current_user = None

    while True:
        if not current_user:
            print("\n******* Menu_principal********")
            print("1. S'inscrire")
            print("2. Se connecter")
            print("0. Quitter")
            choix = input("votre choix: ").strip()

            if choix == "1":
                creer_utilisateur()
            elif choix == "2":
                current_user = login()
            elif choix == "0":
                print("Au revoir !")
                break
        else:
            # Menu pour user normal
            if current_user["role"] == "user":
                print(f"\n---*****Tableau de bord ({current_user['nom']})*****---")
                print("1. Créer un ticket")
                print("2. Voir mes tickets")
                print("3. modifier mon ticket")
                print("4. supprimer mon ticket")
                print("5. Mes demandes urgences")
                print("6. Déconnexion")

                choix = input("votre choix:  ").strip()

                if choix == "1":
                    creer_ticket(current_user)
                elif choix == "2":
                    afficher_tickets_user(current_user)
                elif choix== "3":
                    modifier_ticket_user(current_user) 
                elif choix== "4":
                    supprimer_ticket_user(current_user) 
                elif choix== "5":
                    afficher_alertes_urgences(current_user)      
                elif choix == "6":
                    current_user = None
                    print("Déconnecté avec succès !")

            # Menu pour admin
            elif current_user["role"] == "admin":
                print(f"\n ---Tableau de bord (ADMIN: {current_user['nom']}) ----")
                print("1. Voir tous les tickets")
                print("2. Changer statut_ticket ")
                print("3. Déconnexion")
                choix = input("votre choix:  ").strip()

                if choix == "1":
                    afficher_tous_tickets()
                elif choix == "2":
                    changer_statut_ticket()
                elif choix == "3":
                    current_user = None
                    print("Déconnecté avec succès !")




#  Programme principal 
if __name__ == "__main__":
    menu_principal()