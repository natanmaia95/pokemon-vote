






from operator import attrgetter


class VoteDatabase:
    
    def __init__(self):
        self._votes_ = dict()
        
        
    def add_vote(self, id):
        if self._votes_.get(id) == None:
            self._votes_[id] = 0
        self._votes_[id] = self._votes_[id] + 1
        
        print("Votes: ", self._votes_)
    
    
    def make_rankings(self):
        def sort_func(a, b):
            if a["votes"] > b["votes"]: return True
            if b["votes"] > a["votes"]: return False
            return a["pokemon_id"] < b["pokemon_id"]
            
        entries_list = []
        for key, value in self._votes_.items():
            entries_list.append({
                "pokemon_id": int(key),
                "votes": value
            })
        
        decorated = [(entry["votes"], -entry["pokemon_id"], entry) for entry in entries_list]
        decorated.sort(reverse=True)
        sorted_entries = [entry for (_votes, _pid, entry) in decorated]
        # entries_list.sort(lambda entry: (entry["votes"], -entry["pokemon_id"]), reverse=True)
        # sorted_entries = sorted(entries_list, key=attrgetter('votes', 'pokemon_id'), reverse=True)
        return sorted_entries
     