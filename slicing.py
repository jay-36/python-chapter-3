# slice(start, stop, step)



#basic
s = "abcdefg"
print(s[2:5])    # 'cde'
print(s[:3])     # 'abc'
print(s[3:])     # 'defg'


#Strides and reverse
a = [0,1,2,3,4,5,6,7]
print(a[::2])    # [0,2,4,6]
print(a[::-1])   # [7,6,5,4,3,2,1,0]


#Copying a list
b = a[:]         # shallow copy


#Slice assignment
lst = [1,2,3,4,5]
lst[1:4] = [9,9]     # lst becomes [1,9,9,5]
# with step:
lst = [0,1,2,3,4,5]
lst[::2] = [10,20,30]  # valid only if lengths match; result: [10,1,20,3,30,5]


#Reversing a string
s[::-1]  # reversed string
