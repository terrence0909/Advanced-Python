class MyClass:

    # Class variables
    var1 = "Tshepo"
    var2 = "Tau"

    # Instance variables 
    def __init__(self, dyna1, dyna2, dyna3):
        self.dyna1 = dyna1      # Public variable 
        self.__dyna2 = dyna2    # Private variable
        self._dyna3 = dyna3     # Protected variable

    def func1(self):
        print(f"Hello World, {self.dyna1}")

    def func2(self):
        print(f"Sup bro, {self.__dyna2}")
    
    def func3(self):
        print(f"You good, {self._dyna3}")

obj = MyClass("abc","def","ghi")
obj.dyna1 = "123"
print(obj.dyna1)
obj.func1()

print(obj.__dyna2)