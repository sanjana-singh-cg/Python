#####10 QUESTIONS#####

# text=(input("enter your number: "))
# target=(input("enter your target: "))
# found=False

# for i in range(len(text)-len(target)+1):
#     if text[i:i+len(target)]==target:
#         found=True
#         break
# if found:
#     print("Caught")
# else:
#     print("Escaped")



word=input("enter your string: ")
output=""
count=0
for i in range(len(word)):
    if word[i]=="aeiou":
        count+=1
    print(count)
    