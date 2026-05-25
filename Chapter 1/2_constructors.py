class MyClass:

    # Class variables
    var1 = "Tshepo"
    var2 = "Tau"

    # Instance variables 
    def __init__(self, dyna1, dyna2, dyna3):
        self.dyna1 = dyna1
        self.dyna2 = dyna2
        self.dyna3 = dyna3

    def func1(self):
        print(f"Hello World, {self.dyna1}")

    def func2(self):
        print(f"Sup bro, {self.dyna2}")
    
    def func3(self):
        print(f"You good, {self.dyna3}")


obj = MyClass("abc","def","ghi")
obj.func1()

# Another way to call the function
MyClass.func2(obj)

new_obj = MyClass("abc","def","ghi")
new_obj.var2 = "Terrence"
print(new_obj.var2)

