from datetime import datetime, time

from src.appliance_scheduling.models.schedule import Schedule
from src.appliance_scheduling.models.scheduler import Scheduler
from src.appliance_scheduling.models.thermostat import Thermostat



class ApplianceScheduling:
    @staticmethod
    def demo_appliance_scheduling():
        print("-----------------------------------\nInstantiating thermostat...")
        home_thermostat = Thermostat(False, None, 30, 0)

        print("Setting up schedules...")
        schedule_1, schedule_2 = Schedule("Morning", time(6, 00, 00), time(8, 30, 00), 21), Schedule("Evening", time(17, 30, 00), time(23, 30, 00), 23)
        scheduler = Scheduler([schedule_1, schedule_2], home_thermostat)

        print("Applying active schedule...")
        scheduler.apply_schedule(datetime.now().time())
        
        response = ""
        while response != "q":
            scheduler.apply_schedule(datetime.now().time())

            print("\nWhat would you like to demo?\n")
            print(" 1. View all schedules")
            print(" 2. View active schedule")
            print(" 3. Get thermostat reading")
            print(" 4. Add a schedule")
            print(" 5. Delete a schedule")

            response = input("\nEnter 1, 2, 3, 4, 5 or q to exit: ")
            if response == "1":
                print(f"\n{scheduler.get_all_schedules_table()}")
            elif response == "2":
                print(f"\n{scheduler.get_active_schedule_table(datetime.now().time())}")
            elif response == "3":
                print(f"Thermostat is {f"on at {home_thermostat.temperature}°C" if home_thermostat.heating_on else "off"}.")
            elif response == "4":
                new_name = input("Schedule name: ")
                new_start = input("Starts at (HHMM): ")
                converted1 = time.strptime(new_start, "%H%M")
                new_end = input("Ends at (HHMM): ")
                converted2 = time.strptime(new_end, "%H%M")
                new_temp = int(input("New temperature (°C): "))
                scheduler.add_schedule(Schedule(new_name, converted1, converted2, new_temp))
                print(f"\nAdded schedule {new_name}.")
            elif response == "5":
                print(f"\n{scheduler.get_all_schedules_table()}\n")
                to_delete = input("Name of schedule to delete: ")
                scheduler.delete_schedule(to_delete, datetime.now().time())
                print(f"Deleted schedule '{to_delete}'")

        print("Exited appliance scheduling")
