from codrone_edu.drone import *

def initialize():
    global drone
    drone: Drone = Drone()
    drone.pair()

def main():
    drone.takeoff()
    drone.hover(4)
    drone.land()

def shutdown():
    drone.close()

if __name__ == "__main__":
    initialize()
    main()
    shutdown()
