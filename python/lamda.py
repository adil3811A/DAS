

num = [2,5,1,3,2,1]


# double = list(map(lambda x: x*2 , num))
# print(double)


# odds =  list(map(lambda x: x%2 != 0 , num))
# print(odds)


students = [("Emil", 25), ("Tobias", 22), ("Linus", 28)]
sorted_students = sorted(students, key=lambda x: x[1])
print(sorted_students)