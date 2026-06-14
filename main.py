from datetime import datetime
import time

from python_simulation.gps_simulator import (
    normal_movement,
    parked_vehicle,
    stolen_vehicle
)

from python_simulation.geofence import (
    check_geofence
)

from python_simulation.theft_detector import (
    detect_theft
)

from python_simulation.logger import (
    initialize_csv,
    log_data
)

from python_simulation.report_generator import (
    generate_pdf
)

from dashboard.dashboard import (
    generate_dashboard
)

initialize_csv()

print("=" * 50)
print("Vehicle Tracking Started")
print("=" * 50)

scenarios = [

    ("PARKED", parked_vehicle),

    ("NORMAL", normal_movement),

    ("NORMAL", normal_movement),

    ("NORMAL", normal_movement),

    ("STOLEN", stolen_vehicle),

    ("STOLEN", stolen_vehicle)
]

for scenario_name, scenario in scenarios:

    lat, lon = scenario()

    inside, distance = check_geofence(
        lat,
        lon
    )

    theft = detect_theft(
        inside
    )

    status = "SAFE"

    if theft:
        status = "THEFT ALERT"

    maps_url = (
        f"https://maps.google.com/?q={lat},{lon}"
    )

    timestamp = datetime.now()

    print("\n")
    print("=" * 50)

    print(
        "Scenario:",
        scenario_name
    )

    print(
        "Latitude:",
        round(lat, 6)
    )

    print(
        "Longitude:",
        round(lon, 6)
    )

    print(
        "Distance:",
        round(distance, 3),
        "km"
    )

    print(
        "Status:",
        status
    )

    print(
        "Map:",
        maps_url
    )

    row = [

        timestamp,

        lat,

        lon,

        round(distance, 3),

        status,

        maps_url
    ]

    log_data(row)

    time.sleep(1)

generate_dashboard()

generate_pdf()

print("\n")
print("=" * 50)
print("Simulation Complete")
print("=" * 50)