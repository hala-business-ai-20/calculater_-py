print("-------------Calculator---------------------------------------------")

num1 = float(input("Enter the first Number:"))
operator = input ("enter the OP:")
num2 =  float (input("Enter the Second Number:"))
 
if operator == "+":
 print(num1 + num2)
elif operator == "-":
 print(num1 - num2)
elif operator == "/":
 print(num1 / num2)
elif operator == "*":
 print(num1 * num2)
else: 
    print ("wrong, try again ")
    