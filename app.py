# # Variables

# a=45
# print(type(a))

# name="hello world"
# print(name)
# print(type(name))

# age=True
# print(type(age))

# b=45.6
# print(b)
# print(type(b))

# #double
# c=45.666666
# print(c)
# print(type(c))


# # non primitive 
# # list , tuple, dict, set

# marks=[34,67,90,"science","social","maths"]
# print(marks)
# print(type(marks))
# print(marks[2])
# marks[2]=80
# print(marks[2])

# a=40
# b=20
# c=30
# a=c
# b=c
# print(a,b,c)

# # a=5000 , b=4000, c=20% of a ; value of a+c+b=?

# a=5000
# b=4000
# c=0.2*a
# print(a+b+c)

# passmarks=[2,5,0,35,13,8,21,90,76]
# for i in passmarks:
#     if i>35:
#         print("pass marks",i)


# marks = [2,78,34,90,45,7,9]
# marks.sort()
# print(marks[:2])

# ages=(20,30,12,89,67)
# print(type(ages))
# print(ages[2])

# print('reverse')
# print(ages[::-1])

# print('ascending')
# l1=list(ages)
# l1.sort()
# t1=tuple(l1)
# print(t1[:2])

# print(t1[-3:])

# # palindrome
# st="hello"
# print(st==st[::-1])

# # user should enter one input in the python program which is tored in the variable that variable is with in the tuple if the user input is statisfy the number then output should be display found or not found

# user=int(input("Enter the input: "))
# l1=[45,89,90,12,45,21]
# if(user in l1):
#     print(f"{user} value is found")
# else:
#     print(f"{user} Not found")

# dict={
#     "title":"ikigai",
#     "price":150,
#     "author":"Keira Miki"
# }
# dict['title']="how to influence the people"
# print(dict)

# items={"books","machines","instruments"}
# print(type(items))

a=23
b=90
def add(): #pass by value
    return a+b
# add(23,90) #pass by reference
print(add())