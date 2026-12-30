class MyClass:

    # class variables
    var1 = "Abhi"
    var2 = "Suryawanshi"

    # constructor
    def __init__(self, dynamic_var1, dynamic_var2, dynamic_var3):
        self.dynamic_var1 = dynamic_var1  # Public Variable
        self.__dynamic_var2 = dynamic_var2  # Private Variable use __ to create private variable, we cannot change this
        self._dynamic_var3 = dynamic_var3  # Protected variable use _ to create protected variable

    # class methods
    def myfunc1(self):
        print(f"Hello {self.dynamic_var1}")

    def myfunc2(self):
        print(f"Hello {self.__dynamic_var2}")

    def myfunc3(self):
            print(f"Hello {self.__dynamic_var3}")

obj = MyClass("Abhijeet", "Suryawanshi", "Data")
obj.dynamic_var1 = "pqr"
print(obj.dynamic_var1)

# This create new varaible did not change the Private Variable
obj.dynamic_var2 = "stu"
print(obj.dynamic_var2)
obj.myfunc2()

