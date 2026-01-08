num1 = int(input("enter first number: "))
num2 = int(input("enter second number: ")) 
ch = input("enter operation (+, -, *,/): ")

result = 0

if ch == '+':
    result = num1 + num2 
elif ch =='-':
    result = num1 - num2

print(num1,ch,num2,":", result)