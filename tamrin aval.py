"""from random import randint
computer_number=randint(1,10)
print(computer_number)
my_number=int(input('enter your number: '))
if computer_number==my_number:
    print('you win!')
else:
    if computer_number>5:
        print('number is mor than 5 or 5')
    else:
        print('number is less than 5')
    my_number2=input('enter your number: ')
    if my_number2==computer_number:
        print('you win!')
    else:
        print('you lose')"""

from  datetime import datetime
def warning(my_time):
    from datetime import datetime
    while True:
     system_time=str(datetime.now().time())
     system_time=system_time[:5]
     if my_time==system_time:
        print("wake up")
        break
     else:
         continue

warning('13:41')
