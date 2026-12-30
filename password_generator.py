# password history
#  add digits
import random
upper_case = "HGDERHGDSFJHBFUYEIRNMCBHGATDUISDFGIOQWOIJCZXBHAYDTGSKDFHBNX"
lower_case = "hghturyabahjuuytcghnbskjjreikdfilabaafrvfjashjvewjhbqwerjbba"
special_characters = "@#$%^*?"
numbers = "range(0, 10)"
password = (
            random.choices(upper_case, k=2)+
            random.choices(lower_case, k=2))

while True:
    length = int(input("Enter the length of character "))
    if length<10:
        print("length can't be smaller than 10")
        continue
    break
    
user_need = input("Do u wanna add special charracter(#$^*&*@) in password ").lower().strip()
if user_need=="yes":
    password=(random.choices(upper_case, k=2)+
              random.choices(special_characters, k=2)+
              random.choices(lower_case, k=2))
else:
    password=(random.choices(upper_case, k=2)+
              random.choices(special_characters, k=2))

user_need_number=input("Do u wanna enter numbers ").lower().strip()
if user_need_number=="yes":
    password = (
            random.choices(upper_case, k=2)+
            random.choices(lower_case, k=2)+
            random.choices(special_characters, k=2)+
            random.choices(numbers, k=2))
else:
    password=(random.choices(upper_case, k=2)+
              random.choices(special_characters, k=2))





result = "".join(random.choices(password, k=length))

print("Your Password is:", result)