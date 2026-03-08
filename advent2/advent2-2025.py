import math


f=open("advent2/input.txt")
fList=f.read().split(",")

def evenOddFilter(tup):
    if len(tup[0])%2==0:
        return True
    elif len(tup[1])%2==0:
        return True
    elif len(tup[1])-len(tup[0])>1:
        return True
    else:
        return False

tupList=[]
sum=0

for s in fList:
    splitString=s.split("-")
    tupList.append((splitString[0],splitString[1])) 

filterTupList=list(filter(evenOddFilter,tupList))

for tup in tupList:
    for i in range(int(tup[0]), int(tup[1])+1):
        iStr=str(i)
        iLen=len(iStr)

        if iStr[:iLen//2]==iStr[iLen//2:]:
            sum+=i
        
        """elif iStr[:iLen//3]==iStr[(iLen//3):(iLen//3)*2] and iStr[:iLen//3]==iStr[(iLen//3)*2:]:
            sum+=i"""
        
        """elif iStr[:iLen//4] == iStr[(iLen//4):(iLen//4)*2] and \
        iStr[:iLen//4] == iStr[(iLen//4)*2:(iLen//4)*3] and \
        iStr[:iLen//4] == iStr[(iLen//4)*3:]:
            sum += i
            print(i)"""
        #elif iStr[:iLen//4]==iStr[(iLen//4):(iLen//4)*2] and iStr[:iLen//4]==iStr[(iLen//4)*2:(iLen//4)*3] and iStr[:iLen//4]==iStr[(iLen//4)*3:(iLen//4)*4]:
                #sum+=i
                

print(sum)