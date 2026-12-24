# Question: Write a program, which will find all such numbers between 1000 and 3000 (both included) such that each digit of the number is an even number. The numbers obtained should be printed in a comma-separated sequence on a single line.

# Hints: In case of input data being supplied to the question, it should be assumed to be a console input.

result  = []
for i in range(1000 , 3001 , 2):
    # result.append(str(i))
    x = str(i)
    if int(x[0]) % 2 == 0 and int(x[1]) % 2 == 0 and int(x[2]) % 2 == 0 and int(x[3]) % 2 == 0:
        result.append(x)
    
print(",".join(result))


