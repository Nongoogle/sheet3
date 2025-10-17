d1={"hamdy":90,"mohamed":80,"ali":70}
d2={"hamdy":85,"essam":70,"ali":60}
d={}
print(d1)
print(d2)
for i in d1:
    if i in d2:
        d[i]=d2[i]
    else:
        d[i]=d1[i]  
print(d)                    