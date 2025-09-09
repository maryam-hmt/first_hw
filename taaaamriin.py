my_str=input('enter yor word')

number=[]
for ch in my_str:
    if ch.isnumeric():
        number.append(ch)
    else:
        print(f'{ch} is not number')

print(f'the numbers in text: {number}')







