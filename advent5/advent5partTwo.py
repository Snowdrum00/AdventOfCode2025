"""Doesn't work currently, with all tups, go through and check if they can instead extend another set. Do this until the amount of tuples no longer decreases.
Then you can be sure that no range is overlapping with another one. Then you can just use tup[1]-tup[0] for the amount of fresh in each range and add them together.
"""
f=open("advent5/inputPartTwo.txt")

freshSet=set()
count=0

def tupSize(tup):
    return (tup[1]-tup[0])+1

def biggerTup(tup1,tup2):
    return tup1 if tupSize(tup1) > tupSize(tup2) else tup2

def smallerTup(tup1,tup2):
    return tup2 if tupSize(tup1) > tupSize(tup2) else tup1

def lowerTup(tup1, tup2):
    return tup1 if tup1[0] < tup2[0] else tup2

def higherTup(tup1, tup2):
    return tup1 if tup1[1] > tup2[1] else tup2

def isBetween(n, tup):
    return n-tup[0]>=0 and n-tup[1]<=0

def isContained(tup1, tup2):
    bigger= biggerTup(tup1, tup2)
    smaller= smallerTup(tup1, tup2)

    return smaller[0]>=bigger[0] and smaller[1]<=bigger[1]

"""def isHangingBelow(tup1, tup2):
    return isBetween(tup1[1], tup2)"""

def isHangingAbove(tup1, tup2):
    return isBetween(tup1[0], tup2)

        

for l in f:
    hyphenPos=l.find("-")
    firstFresh=int(l[:hyphenPos])
    lastFresh=int(l[hyphenPos+1:])

    freshSet.add((firstFresh, lastFresh))

print(len(freshSet))

for t in range(10):
    for i in freshSet.copy():
        for j in freshSet.copy():
            freshSet.discard(j)
            if isContained(i, j):
                freshSet.add(biggerTup(i, j))
            elif isHangingAbove(i, j):
                freshSet.add((lowerTup(i, j)[0],higherTup(i, j)[1]))
            #elif isHangingBelow(i, j):
                #freshSet.add((lowerTup(i, j)[0],higherTup(i, j)[1]))
            else:
                freshSet.add(j)

for tup in freshSet:
    count+=tupSize(tup)

print(len(freshSet))
print(count)