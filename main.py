import src.Security_and_Safety.Security as Security
from src.fire_safety.fire_safety import FireSafetySystem
from src.appliance_scheduling.appliance_scheduling import ApplianceScheduling
from src.occupancy_monitoring.occupancy_monitor import OccupancyMonitor

def main():
    print("Hello from com5024-smart-home-automation!")
    
    response = ""
    while response != "5":
        print("\nDo you want:\n 1. Home Security\n 2. Fire Safety\n 3. Appliance Scheduling\n 4. Occupancy Detection\n 5. Quit")
        response = input("Enter the number of your choice: ")
        
        print("\n----------------------------------------------------\n")
        if response == "1":
            print("You selected Home Security.")
            security_system.example_feature()
        elif response == "2":
            print("You selected Fire Safety.")
            FireSafetySystem.demo_fire_safety()
        elif response == "3":
            print("You selected Appliance Scheduling.")
            ApplianceScheduling.demo_appliance_scheduling()
        elif response == "4":
            print("You selected Occupancy Detection.")
            OccupancyMonitor.demo_occupancy()
    print("Exited")

if __name__ == "__main__":
    security_system = Security.securitySensors(name="My Home Security System")

    main()
