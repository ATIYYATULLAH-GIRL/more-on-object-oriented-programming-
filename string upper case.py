class IOstring:
    def __init__(self):
        self.str=""
    def getString(self):
        self.str=input("Enter a string: ")
    def print_String(self):
        print("The result is", self.str.upper())
str1=IOstring()
str1.getString()
str1.print_String()