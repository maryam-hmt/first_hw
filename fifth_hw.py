def find_geranesh (m:int,g:float,h:int):
    """
     try to find geranesh
    :param m: the thing
    :param g: weight
    :param h: higt
    :return:
    """
    u=m*g*h
    return u
print(find_geranesh(5,9.8,10))


import logging
logging.basicConfig(filename='artificial_intelligence.log',level=0)
logger=logging.getLogger()



try:
    f=open(file='artificial_intelligence.txt',mode='r')
    logger.log(msg='creat file',level=20)
    text=f.read()
except FileNotFoundError:
 print('file not found')
count_number=0

for i in text:
  if '0'<= i <='9':
        count_number+=1

print(f'{count_number}')

import os
folder_n='maryam_folder'
os.makedirs('maryam_folder')

for i in range(1,101):
    file_name=(f'file_{i}.txt')
try:
    f=open(file=file_name,mode='w')
    logger.log(msg='crat file',level=20)
        pass
    except FileNotFoundError:
     print('file not found')
