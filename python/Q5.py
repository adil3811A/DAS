# Question: Define a class which has at least two methods: getString: to get a string from console input printString: to print the string in upper case. Also please include simple test function to test the class methods.

# Hints: Use init method to construct some parameters

class Solution:
    
    def __init__(self):
        self.testString  = ""


    def getString(self):
        userinput = input("Enter the String :  ")
        self.testString  = userinput
        
        
    def printString(self):
        print(self.testString.upper())


def testDemo():
    demoClass  = Solution()
    demoClass.getString()
    demoClass.printString()
    
    
testDemo()