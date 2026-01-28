
x = y = z = 0

x = input("Enter add, sub, mul, or div: ")
y = input("Enter a number: ")
z = input("Enter a number: ")
if x == "add":
    print(int(y)+int(z))
elif x == "sub":
   print(int(y)-int(z))
elif x == "mul":
   print(int(y)*int(z))    
elif x == "div":
   print(int(y)/int(z))