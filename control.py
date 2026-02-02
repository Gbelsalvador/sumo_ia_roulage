import traci
import time

sumo_cmd = [
    "sumo-gui",
    "-c", "config.sumocfg",
    "--start",               
    "--quit-on-end", "false"
]

traci.start(sumo_cmd)
print("TraCI connecté")

for step in range(500):
    traci.simulationStep()

    ns = traci.edge.getLastStepVehicleNumber("n_c")
    we = traci.edge.getLastStepVehicleNumber("w_c")

    if ns > we:
        traci.trafficlight.setPhase("c", 0)
        print("NS PRIORITAIRE")
    else:
        traci.trafficlight.setPhase("c", 2)
        print("WE PRIORITAIRE")

    time.sleep(0.3)

traci.close()
