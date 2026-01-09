from flask import Flask, request, render_template
from database import VoteDatabase
from pokemon import get_pokemon_data

database = VoteDatabase()
app = Flask(__name__)






@app.get("/")
def get_home():
    return render_template("home.html")

@app.get("/vote")
def get_vote():
    search_query = request.args.get('search', '').lower()
    
    pokemon_ids = list(range(1, 1025+1))
    pokemon_list = get_pokemon_data(pokemon_ids)
    if search_query.isdigit():
        filtered_pokemon_list = [
            p for p in pokemon_list
            if str(search_query) in str(p["id"])
        ]
    else:
        filtered_pokemon_list = [
            p for p in pokemon_list
            if search_query in p["name"].lower()
        ]
    
    return render_template("vote.html", pokemon_list=filtered_pokemon_list, query=search_query)

@app.post("/vote")
def post_vote():
    form = request.form
    
    vote_id = int(form.get("selected_pokemon", 0))
    if vote_id > 0:
        database.add_vote(vote_id)
        return render_template("vote_ok.html", vote_id=vote_id)
    
    return 400

@app.get("/results")
def get_results():
    # search_query = request.args.get('search', '').lower()
    
    rankings = database.make_rankings()
    max_votes = 0
    pokemon_list = get_pokemon_data([entry["pokemon_id"] for entry in rankings])
    for i in range(len(pokemon_list)):
        pokemon_list[i]["votes"] = rankings[i]["votes"]
        max_votes = max(max_votes, pokemon_list[i]["votes"])
    
    return render_template("results.html", pokemon_list=pokemon_list, max_votes=max_votes)


if __name__ == "__main__":
    app.run(debug=True)