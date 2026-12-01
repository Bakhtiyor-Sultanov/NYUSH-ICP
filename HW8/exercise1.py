dct={}
def somefunc(file):
    with open(file) as f:
        content=f.readlines()
    for i in content:
        id, rest =i.split(";")
        name,courses=rest.split(":")
        courses = courses.split(",")
        dct[name]=courses

somefunc("enrollment.txt")
counts={}
for lists in dct.values():
    for course in lists:
        counts[course]=counts.get(course,0)+1
set_1=set()
set_2=set()
def popular(num):
    for i in dic.values():
        
def shared(dic, nm1, nm2):
    for i in dic[nm1]:
        set_1.add(i)
    for i in dic[nm2]:
        set_2.add(i)
    print(set_1, set_2, set_1.intersection(set_2))
shared(dct,"Alice Wang", "Dana Kim")
        
