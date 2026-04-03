# name='racecar'
# newname=""
# for i in name:
#     if i not in newname:
#         newname +=i
    

# print(name)
# print(newname)

# wap program to reverse string
name='mumbai'
# print(name[::-1])
n=len(name)
nname=''

for i in range(n-1,-1,-1):
    nname += name[i]
    
print(nname)
