class MyClass:

    my_var = 100

    @classmethod
    def _change_value(cls, new_value):
        cls.my_var = new_value

    @staticmethod
    def dummy():
        print("Another one!")

    

obj = MyClass()
print(obj.my_var)
obj._change_value(200)
print(obj.my_var)
obj2 = MyClass
print(obj2.my_var)
obj3 = MyClass
obj3.dummy()
