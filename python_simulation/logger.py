import csv
import os

FILE_PATH = "data/vehicle_history.csv"


def initialize_csv():

    if not os.path.exists(FILE_PATH):

        with open(FILE_PATH, "w", newline="") as file:

            writer = csv.writer(file)

            writer.writerow([
                "Timestamp",
                "Latitude",
                "Longitude",
                "Distance(km)",
                "Status",
                "Google Maps"
            ])


def log_data(row):

    with open(FILE_PATH, "a", newline="") as file:

        writer = csv.writer(file)

        writer.writerow(row)