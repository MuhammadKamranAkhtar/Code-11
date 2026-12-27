class Complex:
    def __init__(self, r ,i):
        self.r = r
        self.i = i

    def _add_(self,c2):
        return Complex(self.r + c2.r, self.i + c2.i) 


    def _multiply_(self,c2):
        return Complex( (self.r * c2.r , self.i * c2.i)) 


c1 = complex(1, 2)
c2 = complex(3, 4)
print(c1 + c2)
print(c1*c2)