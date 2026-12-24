# Question: Write a program that computes the net amount of a bank account based a transaction log from console input. The transaction log format is shown as following: D 100 W 200

# D means deposit while W means withdrawal. Suppose the following input is supplied to the program: D 300 D 300 W 200 D 100 Then, the output should be: 500

# Hints: In case of input data being supplied to the question, it should be assumed to be a console input.

userInput = input("Enter stetment e.g. D 300 D 300 W 200 D 100 : ")
userInputAsList = [num.strip() for num in userInput.split(" ")]
total_amount = 0
for i in range(0,len(userInputAsList) , 2):
    current_item = userInputAsList[i]
    
    if current_item.isalpha():
        if current_item == "D":
            total_amount += int(userInputAsList[i+1])
        elif current_item == "W":
            total_amount -= int(userInputAsList[i+1])
        else:
            print(f"known command {i}")
    else:
        print("Input is not valide")

print(total_amount)