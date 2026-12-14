import sys
import time as Time

class securitySensors:
    def __init__(self, name = "Home Security System"):
        self.name = name
        self.motionDetected = False
        self.door1Open = False
        self.door2Open = False
        self.window1Open = False
        self.window2Open = False
        self.alarmTriggered = False
        self.alarmDisabled = False

    def clearSensors(self):
        self.motionDetected = False
        self.door1Open = False
        self.door2Open = False
        self.window1Open = False
        self.window2Open = False


    def example_feature(self):
        print(f"{self.name} is operational. All sensors are functioning properly.\n Actions: \nMotion Sensor: 'm'\nDoor 1: '1'\nDoor 2: '2'\nWindow 1: 'o'\nWindow 2: 'p'\nOccupant acknowledgment: 'd'\n")
        choice = input("Enter your choice as a string of characters: ")
        choice = choice.lower().strip()
        self.processSensors(choice)

    def processSensors(self, choice):
        NotificationText = ""
        if choice == "":
            print("No sensor activity detected.\n")
            sys.exit()
        if 'm' in choice:
            self.motionDetected = True
            NotificationText += "Motion detected!\n"
        if '1' in choice:
            self.door1Open = True
            NotificationText += "Door 1 is open!\n"
        if '2' in choice:
            self.door2Open = True
            NotificationText += "Door 2 is open!\n"
        if 'o' in choice:
            self.window1Open = True
            NotificationText += "Window 1 is open!\n"
        if 'p' in choice:
            self.window2Open = True
            NotificationText += "Window 2 is open!\n"
        if 'd' in choice:
            self.alarmDisabled = True
            NotificationText = "Occupant acknowledgment received. Alarm disabled.\n"
            print(NotificationText)
        else:
            print(f"Security System Triggered!\nThe following messages were received from the sensors:\n{NotificationText}Alarm will sound in 10 seconds unless occupant acknowledgment is received.")
            currentTime = Time.time()
            disableAcknowledgmentReceived = input("Enter 'd' to acknowledge and disable the alarm: ")
            if currentTime + 10 > Time.time():
                if disableAcknowledgmentReceived.lower().strip() == 'd':
                    self.alarmDisabled = True
                    self.clearSensors()
                    print("Occupant acknowledgment received. Alarm disabled.")
                else:
                    self.alarmTriggered = True
                    print("Alarm sounding! The authorities will be notified.")
            else:
                print("Alarm sounding! The authorities will be notified.")



if __name__ == "__main__":
    home_security = securitySensors()
    home_security.example_feature()