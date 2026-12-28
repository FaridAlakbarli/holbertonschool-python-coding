#!/usr/bin/python3
items=[]
for i in range(100):
    value = "{:02d}".format(i)
    if value[0] != value[1]:
        items.append(value)
print(", ".join(items))
