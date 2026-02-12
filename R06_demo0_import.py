import os                             # N'enlevez pas ces lignes.
os.chdir(os.path.dirname(__file__))   # Elles permettent de se positionner dans le répertoire de ce script

# Q0 : importez le module json
import json


# Q1.
def charger_data_json(p_chemin:str) -> list:
    """Produit une liste de dictionnaires correspondant aux données clients à partir d'un fichier JSON.
    Retourne une liste vide si le fichier n'est pas valide."""
    if os.path.isfile(p_chemin) == False :
        return []
        
    with open(p_chemin, "r") as f_lu :
        data:list = json.load(f_lu)
    return data


if __name__ == "__main__" :
    print("Ce code est dans le 'main'")
    donnees_clients:list[dict] = charger_data_json("clients.json")
    print(donnees_clients[0])

print("Ce code n'est pas dans le main. Exécuté lors de l'import.")