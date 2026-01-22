#Learning conditional statement

#==
#>=
#<=
#!=

#if statement
a=10
b=20
if b>a:
    print('b is greater')




#if-else statement
#if-elif-else statement
elif b==a:
    print('a is equal to b')
else:
    print('a is greater than b')

#nested if statement

#short-cut
result='a is greater' if a>b else 'b is greater'
print(result)

result2='a is greater' if a>b else 'b is greater' if b>a else'a is equal to b'
print(result2)

