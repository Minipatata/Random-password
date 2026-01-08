import random
Upper_case="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
lower_case="abcdefghijklmnopqrstuvwxyz"
Random_password=" "
for u in range(4):
    Random_password += random.choice(Upper_case + lower_case)
print("Here is your new random password:",Random_password)