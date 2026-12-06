import random 
element= "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
path= int(input("введи длинну пароля"))
password=""
for i in range (path) :
    password+=random.choice(element)
print(password)  
