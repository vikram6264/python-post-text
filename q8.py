import os
file = open("employees.text","w")
for i in range(5):
    name = input("enter the name")
    salary = int(input("enter the salary"))
    file.write(f"{name}:{salary}\n")

file.close()  
print("succeseful upload")  



file = open("employees.text","r")
print(file.read())


file = open("employees.text","a")
for i in range(2):
    name = input("enter the name")
    salary = int(input("enter the salary"))
    file.write(f"{name}:{salary}\n")
file.close()

file = open("employees.text","r")
print(file.read())
print("updated file")