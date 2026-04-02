a=ord(input("Enter any key"))

if a>=65 and a<=91:
    print("Uppercase")
elif a>=97 and a<=122:
    print("Lowercase")    
elif a>=48 and a<=57:
    print("Digit")
else:
    print("special character")        

