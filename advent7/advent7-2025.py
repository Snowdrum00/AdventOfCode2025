f=open("advent7/input.txt")

#För att lösa del två: Går det att bara lägga till en dict med alla splitters, räkna hur många gånger de nås, upp till två? Måste då räknas från precis efter inLimits i newLaser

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
        if not visitationDict[coord]:
            if diagram[coord]=="S":
                value=newLaser(dic, aroundTuple(coord, "S"))
                if value:
                    return value
                else:
                    return 0

            elif diagram[coord]=="^":
                bothCount=0
                bothCount+=newLaser(dic, aroundTuple(coord, "W"))
                bothCount+=newLaser(dic, aroundTuple(coord, "E"))
                visitationDict[coord]=True
                return bothCount+1

            else:
                dic[coord]="|"
                value=newLaser(dic, aroundTuple(coord, "S"))
                if value:
                    return value
                else:
                    return 0

diagram=dict()

x=0
y=0

for l in f:
    for c in l:
        if c!="\n":
            diagram.update({(x,y):c})
        x+=1
    y+=1
    x=0

visitationDict=diagram.copy()
for key in visitationDict.keys():
    visitationDict[key]=False

for coordinate, state in diagram.items():
    if state=="S":
        tachyonSplits=newLaser(diagram, coordinate)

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

print(tachyonSplits)

#print(diagram)