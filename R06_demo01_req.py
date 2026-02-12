import requests as rq
from requests import Response
import json

url:str = "https://api.sunrise-sunset.org/json"
parametres:dict = { "lat":45.5135, 
                    "lng": 73.4329,
                    "date":"2025-02-18",
                    "tzid":"Etc/GMT-5" }

# url_complet:str = https://api.sunrise-sunset.org/json?lat=45.5135&lng=73.4329&date=2025-02-18&tzid=Etc/GMT-5


reponse:Response = rq.get(url,params=parametres)
data = reponse.json()
print(json.dumps(data,indent=4))
