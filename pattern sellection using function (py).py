Python 3.13.0 (tags/v3.13.0:60403a5, Oct  7 2024, 09:38:07) [MSC v.1941 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
def star_rat():
    if i in range(1,6):
        if j in range(0,i):
            print('*',end=' ')
        print()

        
def star_lat():
    for i in range(1,6):
        for j in range(5,i,-1):
            print(' ',end=' ')
        for k in range(0,i):
            print('*',end=' ')
        print()

        
def star_pyramid():
    if i in range(1,6):
        if j in range(5,i,-1):
            print(' ',end=' ')
        if k in range(0,i):
            print('*',end=' ')
        print()

while True:
    print('-----------------')
    print('Available choices')
    print('-----------------')
    print('1.star RAT')
    print('2.star LAT')
    print('3.star pyramid')
    print('4.exit')
    choice = int(input('Enter your choice:'))
    if choice == 1:
        star_rat()
    elif choice == 2:
        star_lat()
    elif choice == 3:
        star_pyramid()
    elif choice == 4:
        exit()
    else:
        print('enter valid choice')
        break
