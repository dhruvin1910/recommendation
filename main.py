from fastapi import FastAPI
from recommender import recommend_players

app = FastAPI()

# Dummy player data (later replace with DB)
players = [
    {
        "player_id": 1,
        "name": "Rahul",
        "latitude": 23.0225,
        "longitude": 72.5714,
        "available_from": "18:00",
        "available_to": "22:00"
    },
    {
        "player_id": 2,
        "name": "Aman",
        "latitude": 23.0400,
        "longitude": 72.5900,
        "available_from": "17:00",
        "available_to": "20:00"
    }
]

@app.post("/recommend/players")
def recommend(booking: dict):
    return recommend_players(booking, players)
