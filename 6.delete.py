n=int(input("Enter number of items in dictionary: "))
d={}
for i in range(n):
    key=input("Enter key: ")
    value=input("Enter value: ")
    d[key]=value
print("Original dictionary:",d)    
delete_key=input("Enter key to delete: ")
if delete_key in d:
    del d[delete_key]
    print("Updated dictionary:",d)
else:
    print("Key not found in dictionary.")    