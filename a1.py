class iosstring():
    def __init__(self):
        self.str1=""
    def getstring (self):
        self.str1=input("enter string")
    def printstring (self):
        print("result is ",self.str1.upper())
str1=iosstring()
str1.getstring()
str1.printstring()