# comment intaller un module qu'on n'a pas déjà installé dans python
# https://www.freecodecamp.org/news/how-to-interact-with-web-services-using-python/
# Dans le terminal              pip install requests

# Fake Store REST API
import requests as rq
from requests import Response
import json

BASE_URL = 'https://fakestoreapi.com'
# lien vers la doc :  https://fakestoreapi.com/docs


# faire une demande de tous les produits (GET)
produit:Response=rq.get(f"{BASE_URL}/products")
data_prod=produit.json()
print(data_prod)


#######################################################################
# pour avoir seulement quelques produits
# la documentation de l'API indique qu'il faut un paramètre "limit"

# faire une demande de 3 produits (GET/products?limit=3)
parametres={'limit':3}
produits_3=rq.get(f"{BASE_URL}/products",params=parametres)
print()
print()
print(produits_3.json())



print()
print()
######################################################################
# pour avoir un produit précis
# l'API nous offre /products/productID

# faire une demande pour le produit dont l'id est 18 (GET/products?18)
# Attention ! Il n'y a pas de paramètres à utiliser, tout va dans l'adresse de la requête
premier_produit:Response=rq.get(f"{BASE_URL}/products/1")
data_produit=premier_produit.json()
print(data_produit)




######################################################################
# Une fois la réponse obtenue, on peut convertir la réponse en objet python et les utilisés
# si on veut trier les produits selon leurs catégories





######################################################################
# Ou bien si on veut extraire les noms des tous les clients et les mettres dans une liste.
client:Response = rq.get('https://fakestoreapi.com/users')
client_obj=client.json()
listes_noms:list[str]=[]
for c in client_obj:
    nom:dict=c['name']
    prenom:str=nom['firstname']
    nom_fam:str=nom['lastname']
    nom_complet=f"{prenom} {nom_fam}"
    listes_noms.append(nom_complet)
print(listes_noms)






######################################################################
# Ou encore, on peut aller chercher les produits dans un panier puis aller chercher chacun de ces produits










