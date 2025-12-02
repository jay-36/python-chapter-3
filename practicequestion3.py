# Write a program that:
# ● Takes a sentence as input
# ● Converts it to lowercase
# ● Replaces all spaces " " with underscores "_"
# ● Prints the new string
sentense = input("enter one sentense : ")
sentense = sentense.lower()
sentense = sentense.replace(" ", "_")
print(sentense)