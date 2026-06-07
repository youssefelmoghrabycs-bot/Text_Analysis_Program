
text=input("Enter  your txt => ")

coun=0
space=0

for i in text:
 coun+=1
print("you have  => ",coun,"litters")

words=text.split()
for word in words:
    space+=1
    
print("You have =>", space,"word")


