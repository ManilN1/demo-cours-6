import requests, json
from requests import Response

url:str = "https://api.sunrise-sunset.org/json"
parametres:dict = { "lat":45.5135, 
                    "lng": 73.4329,
                    "date":"2025-02-18",
                    "tzid":"Etc/GMT-5"}


reponse = requests.get(url,params=parametres) # Quelle est le type de reponse ? Ajouter l'indicateur de type



# Si on imprime directement la réponse : on obtient un code status, généralement 200 (ok) ou 404 (erreur)
print(reponse)
print(reponse.status_code)
print(reponse.reason)


# Quelle sont les fonctions d'un objet 'Response' ?
print(dir(reponse))


# Imprimer le contenu de la réponse :
print(reponse.json())