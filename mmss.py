print("A simple calculator")

num1 = float(input("num1: "))
operator = input("Enter operator(+,-,/,*): ")
num2 = float(input("num2: "))

if operator == "+":
   print("Result:",num1+num2)
elif operator == "-":
   print("Result:",num1-num2)
elif operator == "*":
   print("Result:",num1*num2)

elif operator=="/":
  if num2 !=0:
     print("Result:",num1/num2)
  else:
     print("Cannot divide by Zero")

else:
  print("Invalid operator")
