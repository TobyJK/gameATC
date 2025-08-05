class plane:
    def __init__(self, airline, number, model):
        self.airline = airline
        self.number = number
        self.model = model

class landing(plane):
    def __init__(self, airline, number, model, runway, distance, gate):
        super().__init__()
        self.runway = runway
        self.distance = distance
        self.gate = gate
        self.status = "Approaching"

class takeoff(plane):
    def __init__(self, airline, number, model, gate):
        super().__init__(airline, number, model)
        self.gate = gate
        self.status = "Parked"
