a = [2,4,3,5,7,8]
target = 15

def findtwo(x,y):
    newlist=[]
    for i in x:
        for j in x:
            if(i==j):
                break
            if(i+j)==y:
                newlist.append([i,j])
    return newlist

targetlist=findtwo(a,target)
print(targetlist)