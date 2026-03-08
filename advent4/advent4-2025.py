
f=open("advent4/input.txt")

xLimit=140
yLimit=140

testLimits=()
limits=()

def inLimits(x,y):
    return x in range(xLimit) and y in range(yLimit)


def neighbors(x,y):
    grid = [
        (nx, ny)
        for nx in range(x - 1, x + 2)
        for ny in range(y - 1, y + 2)
        if inLimits(nx,ny)
    ]
    grid.remove((x,y))
    return grid

def isAccessable(tup):
    x=tup[0]
    y=tup[1]
    neighboring = neighbors(x,y)
    neighborCount=0
    for n in neighboring:
        if rollDict.get(n) == "@":
            neighborCount += 1
    return neighborCount < 4

rollDict = {}

count=0
x=0
y=0
for l in f:
    for c in l:
        rollDict.update({(x,y):c})
        x+=1
    y+=1
    x=0

for key, value in rollDict.items():
    if value=="@":
        if isAccessable(key):
            print(key)
            count+=1

print(count)