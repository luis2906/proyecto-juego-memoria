class Card:
    def __init__(self, value):
        self.value = value
        self.matched = False
        self.flipped = False

    def flip(self):
        self.flipped = not self.flipped

    def match(self):
        self.matched = True 