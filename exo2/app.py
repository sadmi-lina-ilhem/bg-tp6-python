import json

# 1. et 2. Chaque compte est un dictionnaire ("nom", "solde") dans une liste C
C = [
    {"nom": "compte1", "solde": 500.0},
    {"nom": "compte2", "solde": 2500.0},
    {"nom": "compte3", "solde": 1000.0},
    {"nom": "compte4", "solde": 300.0}
]

# 3. Fonctions deposer et retirer (avec validation des montants et retour JSON)
def deposer(c: dict, somme: float):
    if somme > 0:
        c["solde"] += somme
    else:
        print("Erreur : le montant à déposer doit être strictement positif.")
    
    resultat = {"compte": c["nom"], "solde": c["solde"]}
    return json.dumps(resultat)

def retirer(c: dict, somme: float):
    if 0 < somme <= c["solde"]:
        c["solde"] -= somme
    else:
        print("Erreur : montant invalide ou solde insuffisant.")
        
    resultat = {"compte": c["nom"], "solde": c["solde"]}
    return json.dumps(resultat)

# 4. Fonction afficher le solde total de tous les comptes (retour JSON)
def afficher(c: list):
    total = sum(compte["solde"] for compte in c)
    return json.dumps({"total": total})

# 5. Fonction filtre1000 : retourne les comptes avec solde >= 1000 en JSON
def filtre1000(c: list):
    comptes_filtres = [
        {"compte": compte["nom"], "solde": compte["solde"]} 
        for compte in c if compte["solde"] >= 1000
    ]
    return json.dumps(comptes_filtres)

# 6. Fonction pour trier les comptes par solde décroissant (retour JSON)
def trier_comptes(c: list):
    comptes_tries = sorted(c, key=lambda x: x["solde"], reverse=True)
    return json.dumps(comptes_tries)

# --- Exemples de tests ---
if __name__ == "__main__":
    print("Dépôt de 500 sur compte1 :", deposer(C[0], 500))
    print("Retrait de 200 sur compte2 :", retirer(C[1], 200))
    print("Solde total :", afficher(C))
    print("Comptes avec solde >= 1000 :", filtre1000(C))
    print("Comptes triés par solde décroissant :", trier_comptes(C))
