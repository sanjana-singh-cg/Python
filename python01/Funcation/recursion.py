#1#
# def show(n):
#     if n == 0:
#         print("Stop")
#         return

#     print(n)
#     show(n - 1)
#     print(n)

# show(2)

# 5#

# def countdown(n):
#     if n==0:
#         print("Done!")
#         return
#     print(n)
#     countdown(n-1)
# countdown(3)

# 6#

# def count_up(n):
#     if n==0:
#         return 
#     count_up(n-1)
#     print(n)
# count_up(4)

# 7#

# add=0
# n=int(input("enter your number: "))
# def addition(n):
#     global add
#     add+=n
#     if n==0:
#         return add
#     return addition(n-1)

# print(addition(n))

# 8##

# fac=1
# n=int(input("enter your number: "))
# def addition(n):
#     global fac
#     fac*=n
#     if n==1:
#         return fac
#     elif n==0:
#         return 1

#     return addition(n-1)
# print(addition(n))


# a=0
# n=int(input("enter your number: "))
# def sum(n):
#     global a
#     a=n
#     if n==0:
#         return 0
#     return n+sum(n-1)
# print(sum(n))



# count=0
# def sum(n):
#     global count
#     count+=1
#     if n==count:
#         return
    
#     sum(count+1)
#     print(n)
# sum(4)


# 9#

# n=int(input("enter your number"))
# def num(n):
#     if n<10:
#         return n
#     return n%10 + num(n//10)
# print(num(n))


# 10#
# n=int(input("enter your number: "))
# m=int(input("enter your power: "))
# def power(n,m):
#     if m==0:
#         return 1
#     return n*(power(n,m-1))
# print(power(n,m))



# def count_digits(n):
#     if n == 0:
#         return 0
#     return 1 + count_digits(n // 10)
# print(count_digits(5382))


# def reverse_text(text):
#     if len(text) == 0:
#         return text

#     return reverse_text(text[1:]) + text[0]
# print(reverse_text("cat"))0

# n=int(input("enter your num: "))
# def fibo(n):
#     if n==0:
#         return 0
#     if n==1:
#         return 1
#     return fibo(n-1)+fibo(n-2)
# print(fibo(n))




# assignment 3
# 1
# mess="hello"
# def repeat(n):
#     if n==0:
#         return mess*n
#     print(mess)
#     return repeat(n-1)
# print(repeat(3))

# # 2
# n=int(input("enter your number: "))
# def even(n):
#     if n==0:
#         return "even"
#     if n%2==0:
#         print(n)
#     return even(n-1)
# # print(even(n))


# # 3
# n=int(input("enter your number: "))
# add=0
# def odd(n):
#     global add
#     if n==0:
#         return add
#     if n%2!=0:
#         add+=n
#         print(n)
#     return odd(n-1)
# print(odd(n))




# 4

# n=int(input("enter your number: "))
# count=0
# def first(n):
#     global count
#     if n==0:
#         return count
#     if n%10==5:
#         count+=1
#     return first(n//10)
# print(first(n))


# 5
# n=int(input("enter your number: "))
# count=1
# def first(n):
#     if n==0:
#         return count
#     return n%10*first(n//10)
# print(first(n))


# 6
# 7
# n=int(input("enter your number: "))
# t=int(input("enter your target: "))
# def num(n):
#     if n%10==t:
#         return True
#     return num(n//10)
# print(num(n))


# 8
# n=input("enter your string: ")
# count=0
# def string(n,i):
#     if n==n[i]:
#         count+=1
#         return count
#     return 



# 9
n=input("enter your string: ")
count=0
def check(n,i):
    if n[i]==0:
        return count
    if n[i]=="aeiou":
        count+=1
        return
    return check()
print(check(n,7))


# n=input("enter your str: ")
# def first(n,i,j):
#     if n[i]==n[j]:
#         return True
#     return first(n,i+1,len(str)-1)
# print(first(n,0,len(str)-1))
    