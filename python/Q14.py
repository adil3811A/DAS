# Question: Write a program that accepts a sentence and calculate the number of upper case letters and lower case letters. Suppose the following input is supplied to the program: Hello world! Then, the output should be: UPPER CASE 1 LOWER CASE 9

# Hints: In case of input data being supplied to the question, it should be assumed to be a console input.


userInput = input('e.g. Hello world! : ')
upperCase = 0
lowerCase = 0

for c in userInput:
    if c.isupper():
        upperCase+=1
    elif c.islower():
        lowerCase+=1
    else:
        pass
    
    
print(f'UPPER CASE {upperCase} LOWER CASE {lowerCase}')
