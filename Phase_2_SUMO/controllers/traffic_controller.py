# import traci
# import os
# import sumolib

# # Locate project directory
# project_dir = os.path.dirname(
#     os.path.dirname(os.path.abspath(__file__))
# )

# # SUMO configuration
# sumo_config = os.path.join(
#     project_dir,
#     "config",
#     "simulation.sumocfg.xml"
# )

# # Check configuration
# if not os.path.exists(sumo_config):
#     raise FileNotFoundError(
#         f"Configuration not found: {sumo_config}"
#     )

# # Start SUMO GUI
# sumo_binary = sumolib.checkBinary("sumo-gui")

# sumo_cmd = [
#     sumo_binary,
#     "--delay", "500",
#     "-c", sumo_config
# ]


# try:
#     traci.start(sumo_cmd)

#     print("\n================================")
#     print(" SPEEDSYNC-FOG TRAFFIC MONITOR")
#     print("================================\n")

#     # Adaptive traffic signal timing (seconds)

#     MIN_GREEN = 10
#     LOW_GREEN = 15
#     MEDIUM_GREEN = 25
#     HIGH_GREEN = 40
#     YELLOW_TIME = 3


# def get_green_duration(queue):
#     if queue == 0:
#         return MIN_GREEN
#     elif queue <= 2:
#         return LOW_GREEN
#     elif queue <= 4:
#         return MEDIUM_GREEN
#     else:
#         return HIGH_GREEN


# step = 0

   

#     # Incoming road IDs
# incoming_roads = [
#         "west_in",
#         "east_in",
#         "north_in",
#         "south_in"
#     ]

# while (
#         step < 1000
#         and traci.simulation.getMinExpectedNumber() > 0
#     ):

#         traci.simulationStep()

#         # Count vehicles on each incoming road
#         west = traci.edge.getLastStepHaltingNumber("west_in")
#         east = traci.edge.getLastStepHaltingNumber("east_in")
#         north = traci.edge.getLastStepHaltingNumber("north_in")
#         south = traci.edge.getLastStepHaltingNumber("south_in")

#         total = west + east + north + south

#         # Identify the busiest incoming direction

#         queues = {
#              "West": west,
#              "East": east,
#              "North": north,
#              "South": south
#             }

#         busiest_direction = max(queues, key=queues.get)
#         max_queue = queues[busiest_direction]
#         if max_queue == 0:
#            busiest_direction = "None"

#         # Classify traffic conditions

#         if total == 0:
#           traffic_level = "NO TRAFFIC"

#         elif total <= 2:
#              traffic_level = "LOW"

#         elif total <= 4:
#              traffic_level = "MEDIUM"

#         else:
#             traffic_level = "HIGH"

#         print(
#             f"Step {step:03d} | "
#             f"West: {west} | "
#             f"East: {east} | "
#             f"North: {north} | "
#             f"South: {south} | "
#             f"Total: {total} | "
#             f"Traffic: {traffic_level} |"
#             f"Busiest: {busiest_direction} | "
#             f"Waiting: {max_queue}"
#         )

#         step += 1
# finally:
#     if traci.isLoaded():
#         traci.close()

# print("\nTraffic monitoring completed!")


# import traci
# import os
# import sumolib

# # Locate project directory
# project_dir = os.path.dirname(
#     os.path.dirname(os.path.abspath(__file__))
# )

# # SUMO configuration
# sumo_config = os.path.join(
#     project_dir,
#     "config",
#     "simulation.sumocfg.xml"
# )

# # Check configuration
# if not os.path.exists(sumo_config):
#     raise FileNotFoundError(
#         f"Configuration not found: {sumo_config}"
#     )

# # Start SUMO GUI
# sumo_binary = sumolib.checkBinary("sumo-gui")

# sumo_cmd = [
#     sumo_binary,
#     "--delay", "500",
#     "-c", sumo_config
# ]

# # Adaptive traffic signal timing (seconds)
# MIN_GREEN = 10
# LOW_GREEN = 15
# MEDIUM_GREEN = 25
# HIGH_GREEN = 40
# YELLOW_TIME = 3


# # Calculate green duration based on queue size
# def get_green_duration(queue):
#     if queue == 0:
#         return MIN_GREEN
#     elif queue <= 2:
#         return LOW_GREEN
#     elif queue <= 4:
#         return MEDIUM_GREEN
#     else:
#         return HIGH_GREEN


# step = 0

# ast_phase = None

# try:
#     traci.start(sumo_cmd)

#     print("ACTIVE PROGRAM:", traci.trafficlight.getProgram("center"))
#     print("CURRENT PHASE:", traci.trafficlight.getPhase("center"))
#     print("PHASE DURATION:", traci.trafficlight.getPhaseDuration("center"))

#     print("\n================================")
#     print(" SPEEDSYNC-FOG TRAFFIC MONITOR")
#     print("================================\n")

#     # Incoming road IDs
#     incoming_roads = [
#         "west_in",
#         "east_in",
#         "north_in",
#         "south_in"
#     ]

#     while (
#         step < 1000
#         and traci.simulation.getMinExpectedNumber() > 0
#     ):

#         traci.simulationStep()


#         # Count stopped vehicles on each incoming road
#         west = traci.edge.getLastStepHaltingNumber("west_in")
#         east = traci.edge.getLastStepHaltingNumber("east_in")
#         north = traci.edge.getLastStepHaltingNumber("north_in")
#         south = traci.edge.getLastStepHaltingNumber("south_in")

#         total = west + east + north + south

#         # Calculate queues for each signal group
#         north_south_queue = north + south
#         east_west_queue = east + west

#         # Calculate suggested green durations
#         north_south_green = get_green_duration(north_south_queue)
#         east_west_green = get_green_duration(east_west_queue)

#         # Apply adaptive timing only when a new green phase begins
# current_phase = traci.trafficlight.getPhase("center")

# if current_phase == 0 and current_phase != last_phase:
#     # Phase 0: North-South green
#     traci.trafficlight.setPhaseDuration(
#         "center",
#         max(1, north_south_green - 1)
#     )
#     print(
#         f"ADAPTIVE CONTROL: North-South green set to "
#         f"{north_south_green} seconds"
#     )

# elif current_phase == 2 and current_phase != last_phase:
#     # Phase 2: East-West green
#     traci.trafficlight.setPhaseDuration(
#         "center",
#         max(1, east_west_green - 1)
#     )
#     print(
#         f"ADAPTIVE CONTROL: East-West green set to "
#         f"{east_west_green} seconds"
#     )

#         last_phase = current_phase

#         # Identify the busiest incoming direction
#         queues = {
#             "West": west,
#             "East": east,
#             "North": north,
#             "South": south
#         }

#         busiest_direction = max(queues, key=queues.get)
#         max_queue = queues[busiest_direction]

#         if max_queue == 0:
#             busiest_direction = "None"

#         # Classify traffic conditions
#         if total == 0:
#             traffic_level = "NO TRAFFIC"
#         elif total <= 2:
#             traffic_level = "LOW"
#         elif total <= 4:
#             traffic_level = "MEDIUM"
#         else:
#             traffic_level = "HIGH"

#         print(
#             f"Step {step:03d} | "
#             f"West: {west} | "
#             f"East: {east} | "
#             f"North: {north} | "
#             f"South: {south} | "
#             f"Total: {total} | "
#             f"Traffic: {traffic_level} | "
#             f"Busiest: {busiest_direction} | "
#             f"Waiting: {max_queue} | "
#             f"N-S Green: {north_south_green}s | "
#             f"E-W Green: {east_west_green}s"
#         )

#         step += 1

# finally:
#     if traci.isLoaded():
#         traci.close()

# print("\nTraffic monitoring completed!")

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

# Adaptive traffic signal timing (seconds)
MIN_GREEN = 10
LOW_GREEN = 15
MEDIUM_GREEN = 25
HIGH_GREEN = 40
YELLOW_TIME = 3


# Calculate green duration based on queue size
def get_green_duration(queue):
    if queue == 0:
        return MIN_GREEN
    elif queue <= 2:
        return LOW_GREEN
    elif queue <= 4:
        return MEDIUM_GREEN
    else:
        return HIGH_GREEN


step = 0
last_phase = None

try:
    traci.start(sumo_cmd)

    print("ACTIVE PROGRAM:", traci.trafficlight.getProgram("center"))
    print("CURRENT PHASE:", traci.trafficlight.getPhase("center"))
    print("PHASE DURATION:", traci.trafficlight.getPhaseDuration("center"))

    print("\n================================")
    print(" SPEEDSYNC-FOG TRAFFIC MONITOR")
    print("================================\n")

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

        # Count stopped vehicles on each incoming road
        west = traci.edge.getLastStepHaltingNumber("west_in")
        east = traci.edge.getLastStepHaltingNumber("east_in")
        north = traci.edge.getLastStepHaltingNumber("north_in")
        south = traci.edge.getLastStepHaltingNumber("south_in")

        total = west + east + north + south

        # Calculate queues for each signal group
        north_south_queue = north + south
        east_west_queue = east + west

        # Calculate suggested green durations
        north_south_green = get_green_duration(north_south_queue)
        east_west_green = get_green_duration(east_west_queue)

        # Apply adaptive timing only when a new green phase begins
        current_phase = traci.trafficlight.getPhase("center")

        if current_phase == 0 and current_phase != last_phase:
            # Phase 0: North-South green
            traci.trafficlight.setPhaseDuration(
                "center",
                max(1, north_south_green - 1)
            )
            print(
                f"ADAPTIVE CONTROL: North-South green set to "
                f"{north_south_green} seconds"
            )

        elif current_phase == 2 and current_phase != last_phase:
            # Phase 2: East-West green
            traci.trafficlight.setPhaseDuration(
                "center",
                max(1, east_west_green - 1)
            )
            print(
                f"ADAPTIVE CONTROL: East-West green set to "
                f"{east_west_green} seconds"
            )

        last_phase = current_phase

        print(
    "SIGNAL TIMING CHECK:",
    "Phase =", current_phase,
    "| Remaining =",
    round(
        traci.trafficlight.getNextSwitch("center")
        - traci.simulation.getTime(),
        2
    ),
    "seconds"
)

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
            f"Traffic: {traffic_level} | "
            f"Busiest: {busiest_direction} | "
            f"Waiting: {max_queue} | "
            f"N-S Green: {north_south_green}s | "
            f"E-W Green: {east_west_green}s"
        )

        step += 1

finally:
    if traci.isLoaded():
        traci.close()

print("\nTraffic monitoring completed!")
