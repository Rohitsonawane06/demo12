# Attendance analysis using set operations
all_student={'Rohit','Vishal','Pawan','Sahil','Rahul','Sarthak','Tejas'}
day_1={'Rohit','Pawan','Sahil'}
day_2={'Sahil','Rahul','Vishal','Rahul'}
d=day_1.union(day_2)
both_day=day_1.intersection(day_2)
print('Student are Present in Both Day',both_day)

one_day=day_1.union(day_2)
print('Hows Student are Present One Day:',one_day)

only_day=day_2.difference(day_1)
print('Present only one day but miss second day:',only_day)

absent=d.symmetric_difference(all_student)
print('Absent both Days',absent)
