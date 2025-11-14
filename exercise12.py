number= int(input("enter the number\n"))
if number % 2 == 0:
         print("this is Even number")
else:
         print("this is odd number")
if number % 4 ==0:
        print("the number is a multiple of 4")
else:
        print("the number isn't a multiple of 4")
num= int(input("enter the number to check \n"))
check=int(input( "enter a number to divide by : "))
if num % check ==0:
        print(f"{num} devides evenly by {check} .")
else: 
        print(f"{num} does not divide evenly by {check}")



