a= int(input('Enter the value of a: '))
b= int(input('Enter the value of b: '))
c= int(input('Enter the value of c: '))

if a==b:
    print('a is equal to b')
elif a==c:
    print('a is equal to c')
elif b==a:
    print('b is equal to a')
elif b==c:
    print('b is equal to c')
elif c==a:
    print('c is equal to a')
elif c==b:
    print('c is equal to b')
elif a==b==c:
    print('a,b and c is equal')

           #OR

    if a>b and a>c:
     print('a is greater')

     #using or
     if a>b or a>c:
         print('a is not a least number')

         # not
         if not(a<5):
          print('a>=5')          