class MyClass:

    my_var = 100

    @classmethod
    def change_value(cls, new_value):
        cls.my_var = new_value

obj = MyClass()
print(obj.my_var)
obj.change_value(200)
print(obj.my_var)