class Schedule():
    name: str
    active: bool
    start_time: int
    end_time: int
    temperature: int

    def __init__(self, name: str, active: bool, start_time: int, end_time: int, temperature: int):
        self.name = name
        self.active = active
        self.start_time = start_time
        self.end_time = end_time
        self.temperature = temperature