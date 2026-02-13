from db import get_connection 
from saisie import saisie, saisie_description

def creer_ticket(current_user):
   
    if current_user["role"] != "user":
        print(" Seuls les utilisateurs peuvent créer des tickets.")
        return

    conn, cursor = get_connection()
    if not conn or not cursor:
        print(" Erreur de connexion à la base de données.")
        return

    try:
        print("\n-------Création d'un nouveau ticket --------")
        titre = saisie("titre du ticket: ")
        description = saisie_description("description : ")

      
        options_urgence = {"1": "faible", "2": "moyen", "3": "eleve"}
        print("\nUrgence :")
        for key, val in options_urgence.items():
            print(f"{key}. {val}")

        choix = None
        while choix not in options_urgence:
            choix = input("Votre choix (1-3) : ").strip()
        urgence = options_urgence[choix]

        statut = "En attente"  
    
        cursor.execute("""
            INSERT INTO tickets (titre, description, urgence, statut, user_id)
            VALUES (%s, %s, %s, %s, %s)
        """, (titre, description, urgence, statut, current_user["id"]))
        conn.commit()

        print("Ticket créé avec succès !\n")

    except Exception as erreur:
        print(f"Une erreur est survenue lors de la création du ticket : {erreur}")
        conn.rollback()

    finally:
        cursor.close()
        conn.close()


def afficher_tickets_user(current_user):
    conn, cursor = get_connection()
    if not conn or not cursor:
        print("Erreur connexion")
        return []

    try:
        cursor.execute("""
            SELECT id, titre, description, urgence, statut
            FROM tickets
            WHERE user_id = %s
            ORDER BY id DESC
        """, (current_user["id"],)) 

        tickets = cursor.fetchall()

        if not tickets:
            print("\nVous n'avez encore créé aucun ticket.\n")
            return []

        print(f"\n ------Vos tickets ({current_user['nom']})----- ")
        for t in tickets:
            print(f"ID: {t[0]} | Titre: {t[1]} | Urgence: {t[3]} | Statut: {t[4]}")
            print(f"Description: {t[2]}\n")

        return tickets   

    finally:
        cursor.close()
        conn.close()



def afficher_tous_tickets():
    conn, cursor = get_connection()
    if not conn or not cursor:
        print("Erreur connexion")
        return

    try:
        cursor.execute("""
            SELECT t.id, t.titre, t.description, t.urgence, t.statut, u.nom, u.email
            FROM tickets t
            JOIN users u ON t.user_id = u.id
            ORDER BY t.id DESC
        """)
        tickets = cursor.fetchall()

        if not tickets:
            print("\nAucun ticket dans le système.\n")
            return

        print("\n -----Tous les tickets du système---- ")
        for t in tickets:
            print(f"ID: {t[0]} | Titre: {t[1]} | Urgence: {t[3]} | Statut: {t[4]}")
            print(f"Auteur: {t[5]} ({t[6]})")
            print(f"Description: {t[2]}\n")
    finally:
        cursor.close()
        conn.close()

def changer_statut_ticket():
    conn, cursor = get_connection()
    if not conn or not cursor:
        print("Erreur connexion")
        return
    try:
        cursor.execute("""
            SELECT t.id, t.titre, t.statut, u.nom
            FROM tickets t
            JOIN users u ON t.user_id = u.id
            ORDER BY t.id DESC
        """)
        tickets = cursor.fetchall()
        if not tickets:
            print("Aucun ticket à modifier.")
            return

        print("\n ****** Tickets ***** ")
        for t in tickets:
            print(f"ID: {t[0]} | Titre: {t[1]} | Statut: {t[2]} | Auteur: {t[3]}")

        ticket_id = input("\nEntrez l'ID du ticket à modifier : ").strip()

        options_statut = {"1": "En attente", "2": "En cours", "3": "Résolu"}
        print("Choisissez le nouveau statut :")
        for key, val in options_statut.items():
            print(f"{key}. {val}")

        choix = None
        while choix not in options_statut:
            choix = input("Votre choix (1-3) : ").strip()

        nouveau_statut = options_statut[choix]

        cursor.execute("UPDATE tickets SET statut=%s WHERE id=%s", (nouveau_statut, ticket_id))
        conn.commit()
        print(f"Statut du ticket {ticket_id} mis à jour en '{nouveau_statut}'")

    except Exception as e:
        print("Erreur :", e)
        conn.rollback()
    finally:
        cursor.close()
        conn.close()


def afficher_alertes_urgences(current_user):
   
    conn, cursor = get_connection()
    if not conn or not cursor:
        print("Erreur connexion à la base")
        return

    try:
    
        cursor.execute("""
            SELECT id, titre, description, urgence, statut
            FROM tickets
            WHERE user_id = %s AND urgence = 'eleve'
            ORDER BY id DESC
        """, (current_user["id"],))

        alertes = cursor.fetchall()

        if not alertes:
            print("\nAucun ticket urgent pour le moment.")
            return

        print("\n--- Tickets urgents ---")
        for t in alertes:
            print(f"ID: {t[0]} | Titre: {t[1]} | Statut: {t[4]}")
            print(f"Description: {t[2]}\n")

    except Exception as e:
        print("Erreur :", e)
    finally:
        cursor.close()
        conn.close()


def supprimer_ticket_user(current_user):
    # On affiche d'abord
    tickets = afficher_tickets_user(current_user)

    if not tickets:
        return

    ticket_id = input("\nEntrez l'ID du ticket à supprimer : ").strip()

    conn, cursor = get_connection()

    try:
        cursor.execute("""
            SELECT statut FROM tickets
            WHERE id = %s AND user_id = %s
        """, (ticket_id, current_user["id"]))

        ticket = cursor.fetchone()

        if not ticket:
            print("Ticket non autorisé.")
            return

        if ticket[0] == "Résolu":
            print("Impossible de supprimer un ticket résolu.")
            return

        cursor.execute("DELETE FROM tickets WHERE id = %s", (ticket_id,))
        conn.commit()

        print("Ticket supprimé avec succès.")

    except Exception as e:
        print("Erreur :", e)
        conn.rollback()
    finally:
        cursor.close()
        conn.close()


from db import get_connection
from saisie import saisie, saisie_description


def modifier_ticket_user(current_user):
    tickets = afficher_tickets_user(current_user)

    if not tickets:
        return

   
    try:
        ticket_id = int(input("\nEntrez l'ID du ticket à modifier : ").strip())
    except ValueError:
        print("ID invalide.")
        return

    conn, cursor = get_connection()

    try:
        cursor.execute("""
            SELECT statut FROM tickets
            WHERE id = %s AND user_id = %s
        """, (ticket_id, current_user["id"]))

        ticket = cursor.fetchone()

        if not ticket:
            print("Ticket non trouvé ou non autorisé.")
            return

        if ticket[0] == "Résolu":
            print("Impossible de modifier un ticket résolu.")
            return

        new_titre = saisie("Nouveau titre")
        new_description = saisie_description("Nouvelle description")

        cursor.execute("""
            UPDATE tickets
            SET titre = %s, description = %s
            WHERE id = %s
        """, (new_titre, new_description, ticket_id))

        conn.commit()
        print("Ticket modifié avec succès.")

    except Exception as e:
        print("Erreur :", e)
        conn.rollback()
    finally:
        cursor.close()
        conn.close()
# def Alertes_user():
#         conn, cursor = get_connection()
#         if not conn or not cursor:
#             print("Erreur connexion à la base")
#             return
