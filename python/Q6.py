# Question: Write a program that calculates and prints the value according to the given formula: Q = Square root of [(2 * C * D)/H] Following are the fixed values of C and H: C is 50. H is 30. D is the variable whose values should be input to your program in a comma-separated sequence. Example Let us assume the following comma separated input sequence is given to the program: 100,150,180 The output of the program should be: 18,22,24

# Hints: If the output received is in decimal form, it should be rounded off to its nearest value (for example, if the output received is 26.0, it should be printed as 26) In case of input data being supplied to the question, it should be assumed to be a console input.

import math
c = 50
h = 30
userinput = input("Enter the values user enter multiple values at onces (egs 2,4,6,8) : ")

userinputAsList =[num.strip() for num in userinput.split(",")]

useritemlistAsNumber = [int(x) for x  in userinputAsList]
resultAsList = []
for item in useritemlistAsNumber:
    answer = math.sqrt((2* c * item) / h)   # formula
    resultAsList.append(round(answer))

print(",".join([str(num) for num in resultAsList]))
