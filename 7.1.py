num=[]

for x in range(100,1000):
    if x%17==0:
        num.append(x)
        
print(*num,len(num))
