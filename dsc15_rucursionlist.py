def checksort(a):
    if len(a)==1 or len(a)==0:
        return True
    return a[0]<=a[1] and checksort(a[1:])
l=int(input("Enter lenght of list"))
lis=[]
for i in range(l):
    lis.append(int(input("Enter number")))
if checksort(lis):
    print("sorted")
else:
    print("unsorted")
def sumall(a):
    if len(a)==1:
        return a[0]
    elif len(a)==0:
        return 0
    return a[0]+sumall(a[1:])
print(sumall(lis))
def maxelem(a):
    if len(a)==1:
        return a[0]
    elif len(a)==0:
        return 0
    return max(a[0],maxelem(a[1:]))
print(maxelem(lis))
def lenght(a):
    if a==[]:
        return 0
    return 1+lenght(a[1:])
print(lenght(lis))
