f=open("advent7/input.txt")
#Alldeles för långsam lösning
xLimit=141
yLimit=142

count=0

def inLimits(tup):
    return tup[0] in range(xLimit) and tup[1] in range(yLimit)


def aroundTuple(tup, dir):
    if dir=="N":
        return (tup[0], tup[1]-1)
    if dir=="E":
        return (tup[0]+1, tup[1])
    if dir=="S":
        return (tup[0], tup[1]+1)
    if dir=="W":
        return (tup[0]-1, tup[1])
    
def newLaser(dic, coord):
    if inLimits(coord):
        if diagram[coord]=="S":
            newLaser(dic, aroundTuple(coord, "S"))

        if diagram[coord]=="^":
            newLaser(dic, aroundTuple(coord, "W"))
            newLaser(dic, aroundTuple(coord, "E"))

        else:
            if diagram[coord]!="S":
                dic[coord]="|"
                newLaser(dic, aroundTuple(coord, "S"))
    else:
        global count
        count+=1
        if count%10000==0:
            print(count)


diagram=dict()
trueFalseDiagram=dict()

x=0
y=0

for l in f:
    for c in l:
        if c!="\n":
            diagram.update({(x,y):c})
        x+=1
    y+=1
    x=0

trueFalseDiagram=diagram.copy()
for key in trueFalseDiagram.keys():
    trueFalseDiagram[key]=False

for coordinate, state in diagram.items():
    if state=="S":
        newLaser(diagram, coordinate)

for y in range(yLimit):
    for x in range(xLimit):
        print(diagram[(x,y)], end="")
    print("\n")

for l in f:
    for c in l:
        if c!="\n":
            diagram.update({(x,y):c})
        x+=1
    y+=1
    x=0

print(count)