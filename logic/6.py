amount=int(input("please enter amount for withdraw :"))

print("100 Notes =",amount//100)
print("50 Notes =",(amount%100)//50)
print("20 Notes =",((amount%100)%50)//20)
print("10 Notes =",(((amount%100)%50)%20)//10)
print("5 Notes =",((((amount%100)%50)%20)%10)//5)