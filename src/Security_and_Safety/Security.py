
class securitySensors:
    def __init__(self, name = "Home Security System"):
        self.name = name
        self.motion_detected = False
        self.door1_open = False
        self.door2_open = False
        self.window1_open = False
        self.window2_open = False

    def example_feature(self) -> str:
        return f"Example feature - executed for {self.name}"

if __name__ == "__main__":
    home_security = securitySensors()
    print(home_security.example_feature())