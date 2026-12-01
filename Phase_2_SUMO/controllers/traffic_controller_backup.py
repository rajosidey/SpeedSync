import traci
import os
import sumolib

# Locate project directory
project_dir = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

# SUMO configuration
sumo_config = os.path.join(
    project_dir,
    "config",
    "simulation.sumocfg.xml"
)

# Check configuration
if not os.path.exists(sumo_config):
    raise FileNotFoundError(
        f"Configuration not found: {sumo_config}"
    )

# Start SUMO GUI
sumo_binary = sumolib.checkBinary("sumo-gui")

sumo_cmd = [
    sumo_binary,
    "--delay", "500",
    "-c", sumo_config
]

try:
    traci.start(sumo_cmd)

    print("\n================================")
    print(" SPEEDSYNC-FOG TRAFFIC MONITOR")
    print("================================\n")

    step = 0

    # Incoming road IDs
    incoming_roads = [
        "west_in",
        "east_in",
        "north_in",
        "south_in"
    ]

    while (
        step < 1000
        and traci.simulation.getMinExpectedNumber() > 0
    ):

        traci.simulationStep()

        # Count vehicles on each incoming road
        west = traci.edge.getLastStepVehicleNumber("west_in")
        east = traci.edge.getLastStepVehicleNumber("east_in")
        north = traci.edge.getLastStepVehicleNumber("north_in")
        south = traci.edge.getLastStepVehicleNumber("south_in")

        total = west + east + north + south

        # Classify traffic conditions

        if total == 0:
          traffic_level = "NO TRAFFIC"

        elif total <= 2:
             traffic_level = "LOW"

        elif total <= 4:
             traffic_level = "MEDIUM"

        else:
            traffic_level = "HIGH"

        print(
            f"Step {step:03d} | "
            f"West: {west} | "
            f"East: {east} | "
            f"North: {north} | "
            f"South: {south} | "
            f"Total: {total} | "
            f"Traffic: {traffic_level}"
        )

        step += 1

finally:
    if traci.isLoaded():
        traci.close()

print("\nTraffic monitoring completed!")
