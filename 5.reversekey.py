n=int(input("Enter number of items in dictionary: "))   
d={}
for i in range(n):
    key=input("Enter key: ")                           
    value=input("Enter value: ")                       
    d[key]=value  
print("Original dictionary:",d)
d1={}
for i in d:
    d1[d[i]]=i                                     
print("Reversed dictionary:",d1)