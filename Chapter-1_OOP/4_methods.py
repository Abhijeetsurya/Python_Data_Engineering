class MyClass:

    my_var = 100

    def __init__(self):
        print("This is constructor method")

    def __str__(self):
        return "This is string representation of object"

    
    @classmethod
    def _change_value(cls, new_value):    # Protected class method
        cls.my_var = new_value


    @staticmethod
    def dummy():
        print("This is dummy method")

    
obj = MyClass()
print(obj.my_var)
obj._change_value(200)
print(obj.my_var)
obj2 = MyClass()
print(obj2.dummy())
print(obj2.__str__())





#--------------------------------




