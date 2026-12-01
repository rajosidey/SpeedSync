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
        west = traci.edge.getLastStepHaltingNumber("west_in")
        east = traci.edge.getLastStepHaltingNumber("east_in")
        north = traci.edge.getLastStepHaltingNumber("north_in")
        south = traci.edge.getLastStepHaltingNumber("south_in")

        total = west + east + north + south

        # Identify the busiest incoming direction

        queues = {
             "West": west,
             "East": east,
             "North": north,
             "South": south
            }

        busiest_direction = max(queues, key=queues.get)
        max_queue = queues[busiest_direction]
        if max_queue == 0:
           busiest_direction = "None"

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
            f"Traffic: {traffic_level} |"
            f"Busiest: {busiest_direction} | "
            f"Waiting: {max_queue}"
        )

        step += 1

finally:
    if traci.isLoaded():
        traci.close()

print("\nTraffic monitoring completed!")
