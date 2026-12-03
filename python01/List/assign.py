# PRACTICE ASSIGNMENT

# 1
# num=[12,22,33,44,55]
# a=num.pop(0)
# b=num.pop()
# print(a,b)

# 2
# name=["sanjana","khushi","kanak","navya","sonakshi"]
# name[1]="shivani"
# print(name)


# 3
# num=[1,2,3,4,5]
# for i in range(len(num)):
#     print(num[i])

# 4
# num=[4,5,6,7,8]
# num.append(10)
# num.insert(1,12)
# num.extend([9,12])
# print(num)


# 5
# num=[4,5,6,7,8]
# num.remove(6)
# num.pop(1)
# print(num)

# 6
# num=[4,5,6,7,8]
# print(4 in num)


# 7
# num=[4,5,6,7,8]
# print(len(num))

# 8
# num=[4,5,6,7,8,9,10,11,12,13]
# print(num[:5])


# 9
# num=[4,5,6,7,8,9,10,11,12,13]
# print(num[::2])


# 10
# num=[4,5,6,7,8,9,10,11,12,13]
# a=num[::-1]
# print(a)
# print(num)


# 11
# mat=[
#     [1,2,3],
#     [4,5,6],
#     [7,8,9]
# ]
# print(mat[1][1])


# 12
# mat=[
#     [1,2,7],
#     [3,4,9],
#     [10,11,12]
# ]
# for i in range(len(mat)):
#     for j in range(3):
#        print(mat[i][j],end=" ")
#     print()


# 13
# mat=[
#     [2,4],
#     [6,8]
# ]

# for i in range(len(mat)):
#     add=0
#     for j in range(len(mat[i])):
#         add+=mat[i][j]
#     print(add)


# 14
# num1=[
#     [1,2,3]
#     [10,11,12]]
# num2=[[4,5,6],
#       [44,55,20]]
# for i in range(len())



# ASSIGNMENT
# 1
# num=[]
# length=int(input("enter your length: "))
# for i in range(length):
#     a=num.append(int(input("enter your list integer: ")))
# print("First:",num[0],"Second:",num[-1])


# 2
# num=[]
# length=int(input("enter your length: "))
# for i in range(length):
#     a=num.append(input("enter your color: "))
# select=int(input("enter your index: "))
# print(num[select])


# 3
# num=[]
# length=int(input("enter your length: "))
# for i in range(length):
#     a=num.append(input("enter your list items: "))
# print(num[-2])


# 4
# num=[]
# length=int(input("enter your length: "))
# for i in range(length):
#     a=num.append(int(input("enter your list items: ")))
# select=int(input("enter your index: "))
# item=int(input("enter your new item: "))
# num[select]=item
# print(num)


# 5
# num=[]
# length=int(input("enter your length: "))
# for i in range(length):
#     a=num.append(int(input("enter your list items: ")))
# print(num[:3])


# 6
# num=[]
# length=int(input("enter your length: "))
# for i in range(length):
#     a=num.append(input("enter your list items: "))
# print(num[2:])



# 7
# num=[]
# length=int(input("enter your length: "))
# for i in range(length):
#     a=num.append(int(input("enter your list items: ")))
# print(num[::2])


# 8
# num=[]
# length=int(input("enter your length: "))
# for i in range(length):
#     a=num.append(input("enter your list items: "))
# print(num[::-1])


# 9
# num=[]
# length=int(input("enter your length: "))
# for i in range(length):
#     a=num.append(int(input("enter your list items: ")))
# new=int(input("enter your new item: "))
# b=num.append(new)
# print(num)


# 10
# num=[]
# length=int(input("enter your length: "))
# for i in range(length):
#     a=num.append(int(input("enter your list items: ")))
# num1=[]
# length1=int(input("enter your second list length: "))
# for j in range(length1):
#     b=num1.append(int(input("enter your list item: ")))
# print(num+num1)


# 11
# num=[]
# count=0
# length=int(input("enter your length: "))
# for i in range(length):
#     a=num.append(int(input("enter your list items: ")))
# target=int(input("enter your target value: "))
# for j in range(len(num)):
#     if num[j]==target:
#         count+=1
# print(count)


# 12
# num=[]
# length=int(input("enter your length: "))
# for i in range(length):
#     a=num.append(int(input("enter your list items: ")))
# num.sort()
# print(num)   


# 13
# num=[]
# length=int(input("enter your row length: "))
# column=int(input("enter your column length: "))
# for i in range(length):
#     row=[]
#     for j in range(column):
#         a=row.append(int(input("enter your list items: ")))
#     num.append(row)    
# print(num)
# print(num[1][0])


# 14
# num=[]
# length=int(input("enter your row length: "))
# column=int(input("enter your column length: "))

# for i in range(length):
#     row=[]
#     add=0
#     for j in range(column):
#         a=(int(input("enter your list items: ")))
#         row.append(a) 
#         add+=a
#     num.append(row)  
#     print(add)  
# print(num)


# 15
# num=[]
# row=int(input("enter your row: "))
# column=int(input("enter your coloumn: "))
# for i in range(row):
#     lst=[]
#     for j in range(column):
#         a=lst.append(int(input("enter your list items: ")))
#     num.append(lst)
# print(num)

# num1=[]
# row1=int(input("enter your row: "))
# column1=int(input("enter your coloumn: "))
# for i in range(row1):
#     lst1=[]
#     for j in range(column1):
#         a=lst1.append(int(input("enter your list items: ")))
#     num1.append(lst1)
# print(num1)

# add=0
# for k in range(len(num)):
#     for h in range(len(num1)):
#         add=num[k][h]+num1[k][h]
#         print(add,end=" ")
#     print()
