import random

computer_choices=['1. sang','2. kagaz','3. gachi']

answer='yes'
while answer=='yes':

    computer_choice=random.choice(computer_choices)

    user_choice = input('your choices is sang , kagaz , geichi' )

    if computer_choice==user_choice:
        print('same choice!')
        q=input('do you want to continue? yes/no')
        if q=='yes':
            continue
        else:
            break

    elif computer_choice == 'sang' and  user_choice == 'kagaz' or \
        computer_choice == 'kagaz' and user_choice == 'gachi' or\
        computer_choice=='gachi' and  user_choice== 'sang' :
        print('you win!')
    else:
        print('computer win')

    answer= input('do you want to continue? yes/no\n->')




