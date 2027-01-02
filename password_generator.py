
import random
upper_case = "HGDERHGDSFJHBFUYEIRNMCBHGATDUISDFGIOQWOIJCZXBHAYDTGSKDFHBNX"
lower_case = "hghturyabahjuuytcghnbskjjreikdfilabaafrvfjashjvewjhbqwerjbba"
special_characters = "@#$%^*?"
numbers = "0123456789"
password = (
            random.choices(upper_case, k=2)+
            random.choices(lower_case, k=2))

while True:
    length = int(input("Enter the length of character "))
    if length<10:
        print("length can't be smaller than 10")
        continue
    break
    
user_need = input("Do u wanna add special charracter(#$^*&*@) in password (yes/no) ").lower().strip()
if user_need=="yes":
    password+=random.choices(special_characters, k=2)
elif user_need=="no":
    print("okie")

user_need_number=input("Do u wanna enter numbers ").lower().strip()
if user_need_number=="yes":
    password += random.choices(numbers, k=2)
            
elif user_need_number=="no":
    print("okie")

result = "".join(random.choices(password, k=length))

print("Your Password is:", result)

input("Press Enter to exit... ")




