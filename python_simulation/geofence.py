import math

SAFE_LAT = 12.9716
SAFE_LON = 77.5946

SAFE_RADIUS_KM = 0.5


def calculate_distance(lat1, lon1, lat2, lon2):

    r = 6371

    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)

    a = (
        math.sin(dlat / 2) ** 2
        + math.cos(math.radians(lat1))
        * math.cos(math.radians(lat2))
        * math.sin(dlon / 2) ** 2
    )

    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

    return r * c


def check_geofence(lat, lon):

    distance = calculate_distance(
        SAFE_LAT,
        SAFE_LON,
        lat,
        lon
    )

    if distance > SAFE_RADIUS_KM:
        return False, distance

    return True, distance