import requests

r = requests.get("https://pokeapi.co/api/v2/pokemon?limit=10").json()

for pokemon in r["results"]:
    print(pokemon["name"])