def larger(lis):
    dev = []
    for i in lis:
        if i % 3 == 0:
            dev.append(i)
    if len(dev) == 0:
        print("no number divisible by 3")
    else:
        print("Numbers divisible by 3 are:", max(dev))
          
lis1 = [1,2,3,4,5,6,7,8,9,10]        
larger(lis1)        