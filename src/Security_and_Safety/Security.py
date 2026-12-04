
class securitySensors:
    def __init__(self):
        self.motion_detected = False
        self.door1_open = False
        self.door2_open = False
        self.window1_open = False
        self.window2_open = False

def example_feature() -> str:
    return "Example feature - executed"

if __name__ == "__main__":
    print(example_feature())