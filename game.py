 
import random   
print("Welcome to the Love Calculator!")
name1 = input("Enter your name: ")
name2 = input("Enter your crush's name: ")
combined_names = name1 + name2
lower_case_names = combined_names.lower()
t = lower_case_names.count('t')
r = lower_case_names.count('r')
u = lower_case_names.count('u')
e = lower_case_names.count('e ')

l = lower_case_names.count('l')
o = lower_case_names.count('o')
v = lower_case_names.count('v')         
e = lower_case_names.count('e')
true_score = t + r + u + e
love_score = l + o + v + e
love_percentage = int(str(true_score) + str(love_score))
if (love_percentage < 10) or (love_percentage > 90):
    print(f"Your love score is {love_percentage}%, you go together like coke and mentos.")
elif (love_percentage >= 40) and (love_percentage <= 50):
    print(f"Your love score is {love_percentage}%, you are alright together.")  
else:
    print(f"Your love score is {love_percentage}%")