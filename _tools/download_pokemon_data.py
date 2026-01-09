import requests
import json

def generate_pokemon_mapping(total_pokemon=1025):
    # The PokéAPI allows us to fetch a list of names and URLs in one batch
    base_url = f"https://pokeapi.co/api/v2/pokemon?limit={total_pokemon}"
    
    print(f"Fetching data for {total_pokemon} Pokémon...")
    
    try:
        response = requests.get(base_url)
        response.raise_for_status()
        data = response.json()
        
        pokemon_list = []
        
        for index, entry in enumerate(data['results'], start=1):
            pokemon_id = index
            name = entry['name']
            
            # Constructing the high-quality 'Official Artwork' URL
            # This is more reliable than the standard sprite for websites
            image_url = f"https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/other/official-artwork/{pokemon_id}.png"
            sprite_url = f"https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/{pokemon_id}.png"
            img_sv_url = f"https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/versions/generation-ix/scarlet-violet/{pokemon_id}.png"
            
            pokemon_list.append({
                "id": pokemon_id,
                "name": name.capitalize(),
                "image_url": image_url,
                "sprite_url": sprite_url,
                "img_sv_url": img_sv_url
            })
            
        # Save to JSON file
        with open('pokemon_mapping.json', 'w', encoding='utf-8') as f:
            json.dump(pokemon_list, f, indent=4)
            
        print("Success! 'pokemon_mapping.json' has been created.")
        
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    generate_pokemon_mapping()