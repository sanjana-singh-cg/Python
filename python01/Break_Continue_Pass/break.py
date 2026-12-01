####Assingment#####

# for i in range(1,8):
#     if i==5:
#         break
#     print(i)
# print("Finished")


# limit=int(input("enter your limit: "))
# for i in range(1,limit+1):
#     if i==7:
#         break
#     print(i)

# str=input("enter tour string: ").lower()
# target=input("enter your target: ").lower()
# for i in str:
#     if i==target:
#         print(i)
#         break
#     print(i,end="")

a=input("enter your number: ").split( )
for i in a:
    if int(i)<0:
        break
    print(i)