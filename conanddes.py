class Parrot:

    def __init__(self, name, color):
        self.name = name
        self.color = color

    def speak(self):
        print(self.name, "says: Hello!")


parrot1 = Parrot("Mithu", "Green")
parrot2 = Parrot("Piku", "Blue")

parrot1.speak()
parrot2.speak()
