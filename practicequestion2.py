# Write a program that takes your 
# favorite food name as input and prints:
# ● The middle 3 characters
# ● The last 2 characters
favorite_food = input("Enter your favorite food name: ")
length = len(favorite_food)
middle = length // 2
print("middle three characters are :", favorite_food[middle-1:middle+2])
print("last two characters are :", favorite_food[-2:])