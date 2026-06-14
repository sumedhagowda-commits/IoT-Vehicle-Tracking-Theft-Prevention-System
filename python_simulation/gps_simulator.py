import random

HOME_LAT = 12.9716
HOME_LON = 77.5946


def normal_movement():
    lat = HOME_LAT + random.uniform(-0.002, 0.002)
    lon = HOME_LON + random.uniform(-0.002, 0.002)

    return lat, lon


def parked_vehicle():
    return HOME_LAT, HOME_LON


def stolen_vehicle():
    lat = HOME_LAT + random.uniform(0.01, 0.03)
    lon = HOME_LON + random.uniform(0.01, 0.03)

    return lat, lon