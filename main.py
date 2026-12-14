import src.Security_and_Safety.Security as Security
from src.fire_safety.fire_safety import FireSafetySystem

def main():
    print("Hello from com5024-smart-home-automation!")
    print("Do you want:\n 1. Home Security\n 2. Fire Safety\n 3. Appliance Scheduling\n 4. Occupancy/notifications")
    response = input("Enter the number of your choice: ")

    if response == "1":
        print("You selected Home Security.")
    elif response == "2":
        print("You selected Fire Safety.")
        FireSafetySystem.demo_fire_safety()
    elif response == "3":
        print("You selected Appliance Scheduling.")
        # functionality related to Appliance Scheduling
    elif response == "4":
        print("You selected Occupancy/notifications.")
        # functionality related to Occupancy/notifications


if __name__ == "__main__":
    security_system = Security.securitySensors(name="My Home Security System")

    main()
    security_system.example_feature()
