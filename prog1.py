N=int(input("enter number of element:"))
lst=[]
for i in range(N):
    element=input(f"enter element{i+1}:")
    lst.append(element)

    unique_list=[x for x in lst if lst.count(x)==1]
print("original list:",lst)
print("unique element:",unique_list)
