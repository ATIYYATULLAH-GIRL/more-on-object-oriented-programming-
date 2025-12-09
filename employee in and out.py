class employee:
    def __init__(self):
        print("Employee created")
    def __del__(self):
        print("Employee deleted")
def create_obj():
    print("Creating object")
    obj=employee()
    print("Returning object")
    return obj
print("Calling create_obj")
obj=create_obj()
print("Deleting object")
del obj