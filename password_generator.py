# password generator
import random
upper_case = "HGDERHGDSFJHBFUYEIRNMCBHGATDUISDFGIOQWOIJCZXBHAYDTGSKDFHBNX"
lower_case = "hghturyabahjuuytcghnbskjjreikdfilabaafrvfjashjvewjhbqwerjbba"
special_characters = "@#$%^*?"

password = (
            random.choices(upper_case, k=2)+
            random.choices(lower_case, k=2))

length = int(input("Enter the length of character "))
if length<6:
    print("length can't be smaller than 4")
user_need = input("Do u wanna add special charracter(#$^*&*@) in password ").lower().strip()
if user_need=="yes":
    password=(random.choices(upper_case, k=2)+
              random.choices(special_characters, k=2)+
              random.choices(lower_case, k=2))
else:
    password=upper_case+lower_case
    





result = "".join(random.choices(password, k=length))

print("Your Password is:", result)