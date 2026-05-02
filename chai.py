class Chai:
    def __init__(self, sugar, milk):
        self.sugar = sugar
        self.milk = milk

    def make_chai(self):
        print(f"Chai with {self.sugar} sugar and {self.milk} milk is ready")


chai = Chai(sugar=20, milk=10)
chai.make_chai()
