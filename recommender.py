from utils import haversine

def is_time_overlap(start1, end1, start2, end2):
    return max(start1, start2) < min(end1, end2)

def recommend_players(booking, players, max_distance_km=5):
    recommendations = []

    for player in players:
        # Distance
        distance = haversine(
            booking["box_latitude"],
            booking["box_longitude"],
            player["latitude"],
            player["longitude"]
        )

        if distance > max_distance_km:
            continue

        # Time overlap
        if not is_time_overlap(
            booking["start_time"],
            booking["end_time"],
            player["available_from"],
            player["available_to"]
        ):
            continue

        recommendations.append({
            "player_id": player["player_id"],
            "name": player["name"],
            "distance_km": round(distance, 2)
        })

    # Sort by nearest
    recommendations.sort(key=lambda x: x["distance_km"])
    return recommendations
