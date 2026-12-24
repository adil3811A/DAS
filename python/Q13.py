# Question: Write a program that accepts a sentence and calculate the number of letters and digits. Suppose the following input is supplied to the program: hello world! 123 Then, the output should be: LETTERS 10 DIGITS 3

# Hints: In case of input data being supplied to the question, it should be assumed to be a console input.



userInput = input("e.g. hello world! 123 : ")
letter = 0
digit = 0
for c in userInput:
    if c.isdigit():
        digit+=1
    elif c.isalpha():
        letter +=1
    else:
        pass
        
        
print(f'LETTERS {letter} DIGITS {digit}')



