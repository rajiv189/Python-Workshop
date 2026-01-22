#Input three number and print which is greater

'''a=int(input('Enter the value of a: '))
b=int(input('Enter the value of b: '))
c=int(input('Enter the value of c: '))

if a>b and a>c:
    print('the largest number is a')
    result=print(a)

elif b>a and b>c:
     print('the largest number is b')
     result=print(b)

elif c>a and c>b:
     print('the largest number is c')
     result=print(c)

     #this code in one line
     largest= a if a>b and a>c else b if b>a and b>c else c'''

     #Print day if number from 1 to 7 is enter
number=int(input('Enter a number between 1 to 7'))
days=('sun','mon','tues','wed','thrus','fri','sat')
print('Day is',days[number-1]) if number<=7 else print('milena')