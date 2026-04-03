mylist = ["prashant", "Ashish","komal","ankush","Ashish",77,"sandip", 60.52, "prashant"]

# print(mylist)
# print(type (mylist))
# print(mylist[0])
# print(mylist[1])
# print(mylist[2])
# print(mylist[-1])
# print(mylist[2:4])
# print(mylist[:6])
# print(mylist[1:])
# print(mylist[1:8:3])
# print(mylist[:])
# print(mylist[::-1])

# how to replace value at particular index
# mylist[2]='akshay'
# print(mylist)

# if 'ankush' in mylist:
#     print("yes ankush avilable in mylist")
# else:    
#     print("not avilable in mylist")

# append and extend

# mylist.append('harsh')
# mylist.append('laxman')
# print(mylist)

# mylist.insert(2,'sanket')
# print(mylist)

# mylist.remove('sandip')
# print(mylist)

# newlist= mylist.copy()
# print(mylist)
# print(newlist)

# mylist = [ [ 'prashant',  'jha' ], [ '85.56' ], [ 440022, "yyy" ] ]      
# print("example of multidimensional list: ")      
# print(mylist)      

# print(mylist[0][0])      
# print(mylist[0][1])      
# print(mylist[1][0])      
# print(mylist[2][0])      
# print(mylist[2][1])

# list1=['prashant','jha']
# # print(list1*2)
# list2=[50,25.50,'prashant']
# print(list1+list2)
# del list2
# del list2[2]
# print(list2)

# list2 = [50, 25.50, 'prashant']  
# list2.clear()  
# print(list2)

# name = "prashant"  
# print(name)  
# myname = list(name)  
# print(myname)

# mylist = [40, 30, 20, 10]  
# mylist.reverse()  
# print(mylist)

# mylist = [44, 22, 77, 0, 9, 88]  
# mylist.sort(reverse=True)  
# print(mylist)

# default  sorting order is ascending
# default sorting order is string is alphabetic

# mylist = [44, 22, 77, 0, 9, 88]  
# newlist = mylist  
# mylist[0]='prashant'
# print(id(mylist))   
# print(id(newlist))
# print(mylist)
# print(newlist)

# arr=[[1,2,3,4],
#      [4,5,6,7],
#      [8,9,10,11],
#      [12,13,14,15]

# ]

# for i in range(0,4):
#     print(arr[i].pop(),end=" ")

# arr=[1,2,3,4,5,6]
# for i in range(1,6):
#     arr[i-1] =arr[i]
# for i  in range (0,6):
#     print(arr[i],end=" ")    

# a=[1,2,3,4,5,6,7,8,9,]
# a[::2]=10,20,30,40,50,60
# print(a) # value error: ssign sequece unmatch

# a=[1,2,3,4,5]
# print(a[3:0:-1])