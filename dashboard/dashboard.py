import pandas as pd
import matplotlib.pyplot as plt


def generate_dashboard():

    df = pd.read_csv(
        "data/vehicle_history.csv"
    )

    plt.figure(
        figsize=(8, 5)
    )

    plt.plot(
        df["Latitude"],
        label="Latitude"
    )

    plt.plot(
        df["Longitude"],
        label="Longitude"
    )

    plt.title(
        "Vehicle Movement"
    )

    plt.legend()

    plt.savefig(
        "outputs/movement_graph.png"
    )

    plt.close()

    print(
        "Dashboard Graph Saved"
    )