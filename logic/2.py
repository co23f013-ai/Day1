phy=int(input("Enter marks for physics"))
chem=int(input("Enter marks for chemistry"))
maths=int(input("Enter marks for maths"))
gender=input("enter your gender")

total=phy+chem+maths
percentage=total/3.0

if percentage>= 60 and gender=="male":
    print("Eligible for placement")
else:
    print("Eligible for data entry")
