#f=open(file='book', mode='r')
from datetime import datetime


my_hour=int(input('enter your hour:'))
my_min=int(input('enter your minet:'))
now=datetime.now()
hour_now = now.hour
min_now = now.minute
if 'my_hour'=='hour_now' and 'my_min'=='min_now':
    print(f'wake up its{hour_now , min_now}')
else:
    print('time its wrong')

    book1 = ['kori,Jose sarmago,roman,the book is finished']
    book2 = ['aeenzendagi,dip carnagu,tosee fardi,mojog']
    book3 = ['manshae anvae,charlz darvin,elmi,mojog']
    book4 = ['barbad rafte,margaret mishel,roman,the book is finished']
    all_book = ['aeenzendagi,manshae anvae']
    edame = 'yes'

    name = input('enter your name:')
    password = input('enter your password:')
    while edame == 'yes':
        if name == 'maryam' and password == '1234':
            print('welcom to liberary\n1.search     2.borrow book   3.giving back the book   4.khoroj')
            want = input('enter your choice:')
            if want == 'search':
                wan = input('choese your book:')
                if wan == 'kori' or wan == 'Jose sarmago':
                    print(book1)
                elif wan == 'aeenzendagi' or wan == 'dip carnagu':
                    print(book2)
                elif wan == 'manshae anvae' or wan == 'charlz darvin ':
                    print(book3)
                elif wan == 'barbad rafte' or wan == 'margaret mishel ':
                    print(book4)
                else:
                    print('not found')
                    continue
            if want == 'khoroj':
                 break

            if want == 'borrow book':
                wann = input('choese your book:')
                if wann == 'kori':
                    print('finished')
                if wann == 'aeenzendagi':
                    print('mojod\nyou can take it from reception')
                if wann == 'manshae anvae':
                    print('mojod\nyou can take it from reception')
                if wann == 'barbad rafte':
                    print('finished')
            if want == '3':
                wannn = input('named your book:')
                if wannn == 'kori':
                    print('we added to liberary')
                if wannn == 'barbad rafte':
                    print('we added to liberary')
                else:
                    continue

for i in range(10):
    for j in range(10):
        print(f'{i}*{j}={i*j}')