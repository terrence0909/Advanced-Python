class MyClass:

    # Class variables
    var1 = "Tshepo"
    var2 = "Tau"

    def func1(self, var1, var2):
        print(f"Hello World, this is {var1} {var2}!")

    def func2(self):
        print("Sup bro?")

# Create the python object
obj = MyClass()
obj2 = MyClass()
obj.func1("Tshepo","Tau")
obj2.func2()

