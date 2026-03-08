f=open("advent5/input.txt")

freshSet=set()
count=0

for l in f:
    hyphenPos=l.find("-")
    if hyphenPos!=-1:
        firstFresh=int(l[:hyphenPos])
        lastFresh=int(l[hyphenPos+1:])
        freshSet.add((firstFresh,lastFresh))
    else:
        if l!="\n":
            for t in freshSet:
                if t[1]-int(l)>=0 and t[0]-int(l)<=0:
                    print(int(l))
                    count+=1
                    break

print("\n"+str(count))