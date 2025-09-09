from datetime import datetime
from math import floor
today=datetime.now()
my_birth=datetime(2009,7,6)
ekhtelaf=str(today-my_birth)
spillited_date=ekhtelaf.split()
days=int(spillited_date[0])
years=floor(days/365)

print(f'i am {years}')

