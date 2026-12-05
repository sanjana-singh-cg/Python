####Level 2

# for i in range(1,11):
#     print(i,end=" ")

# n=int(input("enter your number: ").split()[0])
# for i in range(1,n+1):
#     print(i,end=" ")

# n=int(input("enter your number: ").split()[0])
# for i in range(1,n+1):
#     if i%2==0:
#         print(i,end=" ")

# n=int(input("enter your number: ").split()[0])
# for i in range(1,n+1):
#     if i%2==1:
#         print(i,end=" ")

# n=int(input("enter your number: ").split()[0])
# for i in range(1,11):
#     print(i*n,end=" ")

# n=int(input("enter your number: ").split()[0])
# count=0
# for i in range(1,n+1):
   
#     if i%3==0:
#         count+=1
#         print(i,end=" ")
# print()
# print("count->",count)

n=int(input("enter your number: ").split()[0])
count=1
for i in range(n,0,-1):
    count*=i
    print(i,end="")
print()
print(count)

# n=int(input("enter your number: ").split()[0])
# for i in range(1,n+1):
#     print(i*7,end=" ")

# n=int(input("enter your number: ").split()[0])
# count=0
# for i in range(1,n+1):
#     count+=i
# print("count->",count)