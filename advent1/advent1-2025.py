zeroes=0
pos=50
wheelSize=100

"""
f = open("advent1-input.txt")
for s in f:
    if s[0]=="R":
        pos+=int(s[1:])
    else:
        pos-=int(s[1:])
    if (pos%wheelSize)==0:
        zeroes+=1
print(zeroes)
"""

"""
f = open("advent1-input.txt")
for s in f:
    if s[0]=="R":
        pos+=int(s[1:])
        newPos=(pos+int(s[1:]))
    
    else:
        pos-=int(s[1:])
        newPos=(pos-int(s[1:]))

    zeroes+=abs((pos-newPos)//100)
    pos=newPos%100
"""

moves=0

f = open("advent1/advent1-input.txt")
for s in f:
    moves=int(s[1:])
    for x in range(moves):
        if s[0]=="R":
            pos+=1
        else:
            pos-=1
        if (pos%wheelSize)==0:
            zeroes+=1
    

print(zeroes)