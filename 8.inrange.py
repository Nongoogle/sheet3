def sum(start,end):
    sum=0
    for i in range(start+1,end):
        sum+=i
    return sum
start=int(input("Enter start: "))   
end=int(input("Enter end: "))
print("Sum of numbers in range:",sum(start,end))