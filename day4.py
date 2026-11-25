units = int(input("enter number units used: "))
if units <= 100:
    bill = units*1
elif units <= 200:
    bill = 100 * 1 + (units-100)*2
else:
    bill = 100*1 + 100 * 2 + (units - 200)*5
    print ("Elecriciy bill: ₹", bill)
    
    
    
a = int(input("Enter first angle: "))
b = int(input("Enter second angle: "))
c = int(input("Enter third angle: "))
if a == b and b == c and c == a:
    print("Equilateral triangle")
elif a == b or b == c or a == c:
    print("Isosceles Triangle")
else:
    print("Scalene Triangle")
    
    
age = 20
has_id = False 
if age >= 18:
    if has_id:
        print("Entry allowed")
    else:
        print("Show your ID card")
else:
    print("Too young for entry")