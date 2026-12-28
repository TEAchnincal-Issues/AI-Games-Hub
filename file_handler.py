import json
import os


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STORAGE_FILE = os.path.join(BASE_DIR, "storage.json")



def save_players(players):
    with open(STORAGE_FILE, "w", encoding="utf-8") as f:
        json.dump(players, f, indent=4)



def load_players():
    with open(STORAGE_FILE, "r" ,encoding="utf-8") as f:
        players = json.load(f)
    return players