# Write a Python program that takes a 
# user’s name as input and prints:
# 1. The first character
# 2. The last character
# 3. The total length of the name
name = input("enter your name : ")
print(f"first character is {name[0]}")
print(f"last character is {name[-1]}")
print(f"length of name is {len(name)}")
for i in range(len(name)):
    print(name[i])