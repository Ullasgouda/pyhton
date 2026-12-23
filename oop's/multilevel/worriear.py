class character:
    def __init__(self, name):
        self.name = name
        self.stamina = 100

    def rest(self):
        self.stamina = min(100, self.stamina+10)
        return f"{self.name} rests"

    def move(self):
        if self.stamina < 10:
            return "Too tierd"
        self.stamina -= 10
        return f"{self.name} is moving"


class warrior(character):
    def __init__(self, name):
        super().__init__(name)
        self.rage = 0

    def attack(self):
        if self.stamina < 20:
            return "Too Tierd"
        self.stamina -= 10
        self.rage = min(100, self.rage+25)
        return f"{self.name} swinas swards! rage {self.rage}"


class knight(warrior):
    def shield(self):
        if self.stamina < 10:
            return "Too Tierd"
        self.stamina -= 10
        return
