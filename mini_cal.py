import addition
import subtraction
import multiplication
import division
a = int(input("enter a value: "))
b = int(input("enter b value: "))
while True:
    print("----menu----")
    print("press 1 for addition")
    print("press 2 for subtraction")
    print("press 3 for multiplication")
    print("press 4 for division")
    print("press 5 for exit")
    choice = input("enter your choice: ")
    if choice == "1":
        print(addition.add(a,b))
    elif choice == "2":
        print(subtraction.sub(a,b)) 
    elif choice == "3":
        print(multiplication.mul(a,b)) 
    elif choice == "4":
        print(division.divi(a,b)) 
    elif choice == "5":
        print("successfully completed")  
    else:
        print("invalid input")       



