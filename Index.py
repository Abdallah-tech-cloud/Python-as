import secrets
import string

def generer_mot_de_passe(longueur=16):
    # Définit les caractères autorisés (lettres, chiffres et symboles)
    caracteres = string.ascii_letters + string.digits + string.punctuation
    
    # Génère un mot de passe sécurisé
    mot_de_passe = ''.join(secrets.choice(caracteres) for _ in range(longueur))
    
    return mot_de_passe

# Utilisation du programme
nouveau_mdp = generer_mot_de_passe(16)
print(f"Votre nouveau mot de passe sécurisé est : {nouveau_mdp}")
