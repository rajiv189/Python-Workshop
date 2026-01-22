#Learning functions


# def khoko():
#     'just trying the function'
#     print('function banyo')

# khoko()


# def j(name,duita,teenta):
#     print(f'hello{name} {duita} {teenta}')

# j('Rajiv','hari','mohan')


# #pass by reference concept

# list1=[6,1,2,3]
# def passlistfn(list1):
#     print(list1)
#     list1[2]='apple'
#     print(list1)
#     return


# list2=[6,1,2,3]
# print(list2)
# passlistfn(list2)
# print(list2)


# def names(name1,name2): #parameter
#     print(f'{name1} {name2}')

# names('Rajiv','sanju') #argument (parameter and argumnet are indexing same)

#       #or

# names(name2='rajiv',name1='sanju') 



# Return type function
# def add(n1,n2):
#     return n1 + n2

# x= add(1,2)
# print(x)
  
#  #recursion 

# def factorial(n):
#     # Base case: if n is 0, return 1
#     if n == 0:
#         return 1
#     # Recursive case: n * factorial of (n-1)
#     else:
#         return n * factorial(n-1)
# Test the recursive function
#print(factorial(5))  # Output: 120
 



#lambda function
#

# sum= lambda a: a*3

# print(sum(3))


# sum3= lambda a,b,c:a+b+c
# print(sum3(1,2,3))

# def rajeev(n):
#     rusha=lambda a:a*n
#     return rusha

# mydoubler=rajeev(2)
# mytripler=rajeev(3)

# print(mydoubler(11))
# print(mytripler(11))

##it print the square and cube of the number
# def rajeev(n):
#     rusha=lambda a:a**n
#     return rusha

# pow2=rajeev(2)
# pow3=rajeev(3)

# print(pow2(4))
# print(pow3(5))

     