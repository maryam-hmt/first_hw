grads={'amir': [12,23,14],
       'sara':[13,20,11]}
student_name=input('enter the name:')
students_grads=grads.get(student_name)
print(f'{student_name} grads is {students_grads}')
#maximom
maximim_grads=max(students_grads)
print(f'{student_name} maximim grads is {maximim_grads}')
#minimum
minimum=min(students_grads)
print(f'{student_name} maximim_grads is {minimum}')
#average
average=sum(students_grads)/len(students_grads)
print(f'{student_name} average is {average}')
