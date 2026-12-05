import requests
x = input("What pokemon do you want : ")
pokemon = requests.get("https://pokeapi.co/api/v2/pokemon/"+x).json()

# Use this JSON formatter to better visualize the JSON from the Pokemon website
# https://jsonformatter.org/json-viewer

print("Your pokemons name is : " + str(pokemon["name"]))
print("Your pokemons id is : " + str(pokemon["id"]))
print("Your pokemons height is : " + str(pokemon["height"]))
print("Your pokemons weight is : " + str(pokemon["weight"]))
print("Your pokemons type is : " + str(pokemon["types"][0]["type"]["name"]))
print("Your pokemons abilities are : " + str(pokemon["abilities"][0]["ability"]["name"]))
