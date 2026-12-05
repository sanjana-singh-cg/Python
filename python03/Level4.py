# str=input("enter your string: ")
# a=len(str)
# print(a)

# str=input("enter your string: ")
# for i in str:
#     print(i)


n=input("enter your word: ")
count=0
for i in range(len(n)):
    if n[i]=="aeiou":
     count+=1
print(count)
