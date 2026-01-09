import json


def load_pokemon_json():
    with open('static/pokemon_mapping.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
        # Optional: Convert list to dict with ID as key for O(1) lookup
        return {str(poke['id']): poke for poke in data}


def get_pokemon_data(pokemon_ids):
    json_data = load_pokemon_json()
    # print(json_data)
    selected_roster = []
    for id in pokemon_ids:
        data = {
            "name": json_data[str(id)]["name"],
            "image_url": json_data[str(id)]["image_url"],
            "sprite_url": json_data[str(id)]["sprite_url"],
            "img_sv_url": json_data[str(id)]["img_sv_url"],
            "id": id
        }
        selected_roster.append(data)
    
    return selected_roster
