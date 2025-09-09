ege=int(input("enter your ege :"))

if ege<=6 :
    print('you are infant\n')
elif 6<ege<=18 :
    print('you are teenager\n')
elif 18<ege<=45 :
    print('you are young\n')
elif 45<ege<=60 :
    print('you are Middle_ege\n')
elif 60<ege :
    print('you are old\n')
else:
    print('wrong input\n')

name = ['maryam', 'sarina', 'emitis', 'sina', 'hoda']
print( f'the first character of {name[1]} is s ')
print(f'the first character of {name[3]} is s\n')

my_str=input('enter yor word \n')

number=[]
for ch in my_str:
    if ch.isnumeric():
        number.append(ch)
    else:
        print(f'{ch} is not number')

print(f'the numbers in text: {number}')




















