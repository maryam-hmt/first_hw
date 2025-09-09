print('welcom to atm')
def have_my_mojodi():
    my_mojodi=1000000
    return my_mojodi

def show_atm_menue():
    print(' 1.mojodi\n 2.variz\n 3.bardasht\n 4.khrouj\n ')
    return None

def show_my_mojodo():
    print(f'your mojodi is {have_my_mojodi()}\n ')
    return None
def add_mony(mymojodi):
    varizi= int(input('inter your number:\n '))
    finall_mony= mymojodi + varizi
    print(f'your money now is {finall_mony}\n')
    return finall_mony



def get_money_out(mymojodi):
    bardasht = int(input('inter your number:\n '))
    finall_monye = mymojodi - bardasht
    print(f'{finall_monye}')
    return finall_monye

def doing_atm_job():
    while True:
        show_atm_menue()
        choice=input('enter your choice:')
        if choice=='1':
            show_my_mojodo()
        if choice=='2':
            have_my_mojodi()
            add_mony(have_my_mojodi())
        if choice=='3':
            get_money_out(have_my_mojodi())
        if choice=='4':
         print('good bye')
         break
doing_atm_job()






number_lst=[1,3,4,7]
def find_adad(lst_name:list):
    number=number_lst[0]
    max_number = 0

    andis=1

    while andis<len(number_lst):

        if number < number_lst[andis]:
            max_number =number_lst[andis]
            andis += 1
    print(max_number)
    return max_number
find_adad(number_lst)


def open_file():
    f = open(file='new_words',mode='r')
    content=f.read()
    return content
def count_words(content):
    words_1 = content.split()
    len_words=(len(words_1))
    print(f'the count of number is {len_words} word')
    return None

def find_rose_name(content):
    words_1 = content.split()
    if "rose" in words_1:
        print('we have name rose')
    else:
        print('we dont have name rose')
    return None

def find_words_that_start_with_m(content):
    name_lst=[]
    words_1 = content.split()
    for words in words_1:
     if words[0]=="m" or words[0]=="M":
         name_lst.append(words)
    print(name_lst)
    return None

def open_file_2():
    f=open(file='a_names.txt',mode='w')
    return f

def find_words_that_end_with_a(content):
    file = open_file_2()
    words_1 = content.split()
    for name in words_1:
        if name[-1]=='a':
         a_n=file.write(name)
    return None

open_file()
count_words(open_file())
find_rose_name(open_file())
find_words_that_start_with_m(open_file())
find_words_that_end_with_a(open_file())