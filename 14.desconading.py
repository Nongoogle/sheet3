def even(lis):
    dev = []
    for i in lis:
        if i % 2 == 0:
            dev.append(i)
    dev.sort(reverse=True)
    print("Even numbers are:", dev)
lis = {1, 4, 2, 6, 8, 10, 3, 5, 7, 9}
even(lis)        