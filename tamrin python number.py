

my_str="""PYTHON,PYTHON,PYTHON,PYTHON,PYTHON,PYTHON,PYTHON,PYTHON,"""

my_str.count('PYTHON')
tedad=0
for word in my_str:
    if word=='PYTHON':
        tedad+=1
        print(tedad)