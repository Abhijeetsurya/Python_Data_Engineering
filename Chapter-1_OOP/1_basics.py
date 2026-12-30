class MyClass:

    # class variables
    var1 = "Abhi"
    var2 = "Suryawanshi"

    # constructor
    def __init__(self, dynamic_var1, dynamic_var2, dynamic_var3):
        self.dynamic_var1 = dynamic_var1
        self.dynamic_var2 = dynamic_var2
        self.dynamic_var3 = dynamic_var3

    # class methods
    def myfunc1(self):
        print(f"Hello {self.dynamic_var1}")

    def myfunc2(self):
        print(f"Hello {self.dynamic_var2}")

obj = MyClass("Abhijeet", "Suryawanshi", "Data")
obj.myfunc1()
obj.myfunc2()

obj_new = MyClass("pqr", "stu", "vwx")
obj_new.var2 = "Changed"
print(obj_new.var2)