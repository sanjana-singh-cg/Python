# def show_welcome():
#     print("welcome to python")
# show_welcome()

# def add(a,b):
#     print(a+b)
# a=int(input("enter your first number: "))
# b=int(input("enter your first number: "))
# add(a,b)

# a=int(input("enter your first number: "))
# b=int(input("enter your first number: "))
# print(a+b)

# a=10
# b=20
# c=40
# def add(a,b):
#     c=a+b
#     return c

# def sub(a,b):
#     return a-b

# def mul(a,b):
#     return a*b
# result=mul(sub(add(a,b),c),a)
# print(result)

# def double(a):
#     return a*2
# def add(a):
#     return a+5
# result=add(double(10))
# print(result)


# def info(a,b,*args):
#     print(a,b,*args)
# info(1,3,5,7,9,2,4,6,0,12) 

# def info(a,b,/,*,c,d):
#     return a/b, c+d 
# print(info(10,2,c=4,d=7))

# def add(**kwargs):
#     print(kwargs)
# add(a=1,b=3)

# def add(a,b,*args,**kwargs):
#     print(kwargs,args)
#     print(a,b)
# print(add(2,5,5,5,p=5,o=8))

# n = 10

# a = 0
# b = 1

# for i in range(n):
#     print(a, end=" ")
#     c = a + b
#     a = b
#     b = c

# n=5
# f=1
# for i in range(n,0,-1):
#     f*=i
# print(f)

# def info(name,age):
#     print(name,age)
# p={"age":20,"name":"sanjana"}
# print(info(**p))


# items=[]
# def info():
#     items.append("book")
# info()
# print(*items)


# count=1
# output=""
# word=input("enter your string: ").strip()
# length=len(word)

# for i in range(1,length):
#     if word[i]==word[i-1]:
#         count+=1
#     else:
#         output+=word[i-1]+str(count)
#         count=1
# output+=word[length-1]+str(count)
# print(output) 

    

# count=1
# output=""
# word=input("enter your string: ").strip()
# length=len(word)

# for i in range(0,length-1):
#     if word[i]==word[i+1]:
#         count+=1
#     else:
#         output+=word[i]+str(count)
#         count=1
# output+=word[length-1]+str(count)
# print(output)


# i=0
# while i>-10:
#     name="sanjana"
#     i-=1
#     print(i)
# print(name)


# def outer():
#     # mess="enclosing"
#     def inner():
#         # list="local"
#         print(list("hello"))
#         def info():
#             # list="hey"
#             print(list("hey"))
#         info()
#     inner()
# outer()

# message="global"
# def outer():
#     message="enclosing"
#     def inner():
#         nonlocal message
#         message+="local"
#         print(message)
#     inner()
#     print(message)
# outer()

# def outer():
#     list="hi"
#     def inner():
#         global list
#         print(list("hello"))
#     inner()
# outer()

# ##### IMPORTANG TO WRITE IN NOTE ######

# def fun():
#     age=17
#     print(age)
#     return age
# data=fun()
# print(data)
# print(age)


########[[CLOSURE IN PYTHON ->IT ALWAYS IN NESTED FUNCTION->ITS MEAN WHEN WE ACCESED PARENT 
# FUNCTION VARIABLE AFTER COMPLETE PARENT FUNCTION EXECUTION THEN ITS CLOSURE]]######

# def make_counter():
#     count=0
#     def increment():
#         nonlocal count
#         count+=1
#         return count
#     return increment
# counter=make_counter()
# print(counter())
# print(counter())
# print(counter())

#########(RECURSION)##################################################
#########################################################
# add=0
# def counter(n):
#     global add
#     add+=n
#     if n==10:
#         return add
#     return counter(n+1)
# print(counter(1))

# def show(n):
#     if n==0:
#         print("end")
#         return
#     print("start",n)
#     show(n-1)
#     print("back",n)
# show(2)