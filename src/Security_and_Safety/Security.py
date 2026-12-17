import sys
import time as Time

from src.common.notifier.models.recipient import Recipient, RecipientRole
from src.common.notifier.notifier_service import NotifierService


class securitySensors:
    def __init__(self, name = "Home Security System"):
        exampleRecipient = Recipient(
            name="Homeowner",
            role=RecipientRole.HOMEOWNER,
            email="homeowner@example.com",
        )
        self.name = name
        self.recipient = exampleRecipient
        self.motionDetected = False
        self.door1Open = False
        self.door2Open = False
        self.window1Open = False
        self.window2Open = False
        self.alarmTriggered = False
        self.alarmDisabled = False
        self.notifier = NotifierService()

    def clearSensors(self):
        self.motionDetected = False
        self.door1Open = False
        self.door2Open = False
        self.window1Open = False
        self.window2Open = False

    def soundAlarm(self):
        print("Alarm sounding! The authorities will be notified.")
        self.notifier.notify(
            self.recipient,
            "Security Alert: Alarm triggered! Authorities have been notified.",
        )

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
                    self.soundAlarm()
            else:
                self.alarmTriggered = True
                self.soundAlarm()

    def example_feature(self):
        print(f"{self.name} is operational. All sensors are functioning properly.\nActions: \n   Motion Sensor: 'm'\n   Door 1: '1'\n   Door 2: '2'\n   Window 1: 'o'\n   Window 2: 'p'\n   Occupant acknowledgment: 'd'\n")
        choice = input("Enter your choice as a string of characters: ")
        choice = choice.lower().strip()
        self.processSensors(choice)

if __name__ == "__main__":
    home_security = securitySensors()
    home_security.example_feature()