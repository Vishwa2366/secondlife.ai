import math

def calculate_haversine_distance(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    # Radius of the Earth in kilometers
    R = 6371.0
    
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    
    a = math.sin(dlat / 2)**2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon / 2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    
    return R * c

def filter_and_sort_locations(user_lat: float, user_lon: float, locations: list, keyword: str = None) -> list:
    sorted_places = []
    
    for loc in locations:
        # Match keywords if criteria provided
        if keyword and keyword.lower() not in loc.keywords.lower() and keyword.lower() not in loc.type.lower():
            continue
            
        dist = calculate_haversine_distance(user_lat, user_lon, loc.latitude, loc.longitude)
        sorted_places.append({
            "id": loc.id,
            "name": loc.name,
            "type": loc.type,
            "latitude": loc.latitude,
            "longitude": loc.longitude,
            "distance_km": round(dist, 2)
        })
        
    # Sort strictly by distance parameter
    return sorted(sorted_places, key=lambda x: x["distance_km"])