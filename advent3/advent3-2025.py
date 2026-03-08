f=open("advent3/input.txt")
sum=0

for line in f:
    lineLen=len(line)
    first_index_max = max(range(lineLen-2), key=line.__getitem__)
    second_index_max = max(range(first_index_max+1,lineLen), key=line.__getitem__)
    result=int(str(line[first_index_max])+str(line[second_index_max]))
    sum+=result
print(sum)