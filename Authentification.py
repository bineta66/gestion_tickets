import bcrypt
from db import get_connection  
from getpass import getpass
from saisie import saisie_nom

def creer_utilisateur():
    conn, cursor = get_connection()
    if conn is None or cursor is None:
        print("Erreur connexion à la base")
        return

    try:
        nom = saisie_nom("Entrez votre nom : ")

        
        while True:
            email = input("Email : ").strip()
            
            if "@" not in email:
                print("Email invalide : '@' manquant")
                continue
            
            partie_avant, partie_apres = email.split("@", 1)

            if not partie_avant[0].isalpha() or not partie_avant.isalnum():
                print("Email invalide : doit commencer par une lettre et contenir seulement lettres/chiffres avant @")
                continue

            if partie_apres != "gmail.com":
                print("Email invalide : domaine doit être gmail.com")
                continue

            
            cursor.execute("SELECT id FROM users WHERE email=%s", (email,))
            if cursor.fetchone():
                print("Email déjà utilisé.")
                continue

            break  
        password = getpass("Mot de passe : ").strip()

       
        pass_hash = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

       
        cursor.execute("""
            INSERT INTO users (nom, email, password)
            VALUES (%s, %s, %s)
        """, (nom, email, pass_hash))
        conn.commit()

        print("Compte créé avec succès.")

    except Exception as erreur:
        print(f"Une erreur est survenue : {erreur}")
        conn.rollback()

    finally:
        cursor.close()
        conn.close()

def login():
    conn, cursor = get_connection()
    if conn is None or cursor is None:
        print("Erreur connexion à la base")
        return None

    try:
        while True:
            email = input("Email : ").strip()
            if "@" not in email:
                print("Email invalide : '@' manquant")
                continue
            partie_avant, partie_apres = email.split("@", 1)

            if not partie_avant[0].isalpha() or not partie_avant.isalnum():
                print("Email invalide : doit commencer par une lettre et contenir seulement lettres/chiffres avant @")
                continue
            if partie_apres != "gmail.com":
                print("Email invalide : domaine doit être gmail.com")
                continue
            cursor.execute("SELECT id, password, role, nom FROM users WHERE email=%s", (email,))
            user = cursor.fetchone()
            if not user:
                print("Email non trouvé. Réessayez.")
                continue

            break 
        tentatives = 3
        while tentatives > 0:
            password = getpass("Mot de passe : ").strip()
            hash_pass = user[1].encode('utf-8')

            if bcrypt.checkpw(password.encode('utf-8'), hash_pass):
                print(f"Connexion réussie. Bienvenue {user[3]} ! Rôle : {user[2]}")
                return {
                    "id": user[0],
                    "email": email,
                    "nom": user[3],
                    "role": user[2]
                }
            else:
                tentatives -= 1
                print(f"Mot de passe incorrect. Tentatives restantes : {tentatives}")

        print("Compte bloqué après 3 tentatives.")
        return None

    except Exception as e:
        print(f"Une erreur est survenue lors de la connexion : {e}")
        return None

    finally:
        cursor.close()
        conn.close()



# def changer_role_utilisateur():
#     conn, cursor = get_connection()
#     if not conn or not cursor:
#         print("Erreur connexion à la base")
#         return

#     try:
#         cursor.execute("SELECT id, nom, email, role FROM users ORDER BY id")
#         users = cursor.fetchall()

#         if not users:
#             print("Aucun utilisateur trouvé.")
#             return

#         print("\nUtilisateurs ")
#         for u in users:
#             print(f"ID: {u[0]} | Nom: {u[1]} | Email: {u[2]} | Rôle: {u[3]}")

#         user_id = input("\nEntrez l'ID de l'utilisateur à modifier : ").strip()
        
#         cursor.execute("SELECT role FROM users WHERE id=%s", (user_id,))
#         result = cursor.fetchone()
#         if not result:
#             print("Utilisateur non trouvé.")
#             return

#         current_role = result[0]
#         print(f"Rôle actuel : {current_role}")
#         choisir_role = None
#         while choisir_role not in ["user", "admin"]:
#             choisir_role = input("Entrez le nouveau rôle (user/admin) : ").strip().lower()

#         if choisir_role == current_role:
#             print(" L'utilisateur a déjà ce rôle.")
#             return

#         cursor.execute("UPDATE users SET role=%s WHERE id=%s", (choisir_role, user_id))
#         conn.commit()
#         print(f"Rôle de l'utilisateur {user_id} changé en '{choisir_role}'.")

#     except Exception as e:
#         print("Erreur :", e)
#         conn.rollback()
#     finally:
#         cursor.close()
#         conn.close()
