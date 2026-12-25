class state:
    def __init__(self, state_fund):
        self.state_fund = state_fund

    def get_state_fund(self):
        return self.state_fund


class center:
    def __init__(self, central_fund):
        self.central_fund = central_fund

    def get_central_fund(self):
        return self.central_fund


class farmer(state, center):
    def __init__(self, name, state_fund, central_fund):
        state.__init__(self, state_fund)
        center.__init__(self, central_fund)
        self.name = name

    def calculation(self):
        total = self.state_fund + self.central_fund

        print(f"{self.name} received ₹{self.state_fund} from the state")
        print(f"Received ₹{self.central_fund} from the central government")
        print(f"Total fund received: ₹{total}")


obj1 = farmer("Ullasgouda V Patil", 5000, 10000)
obj1.calculation()
