
class ssp():
    def __init__(self, x, y):
        self.a = x
        self.b = y
    
    def paul(self):
        print("Paul")
        print(self.a)
    
    def shankar(self):
        print("Shankar", self.b)
        self.paul()


s = ssp(1, 3)

s.shankar()