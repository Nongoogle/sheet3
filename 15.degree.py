def degree(grade=[]):
    countA=0
    countB=0
    countC=0
    countD=0
    countF=0
    for i in grade:
        if 90<=i<=100:
            countA+=1
        elif 80<=i<90:
            countB+=1
        elif 70<=i<80:
            countC+=1
        elif 60<=i<70:
            countD+=1
        elif 0<=i<60:
            countF+=1
    highest=max(grade)   
    lowest=min(grade)     
    avg=sum(grade)/len(grade)
    res={"A":countA,"B":countB,"C":countC,"D":countD,"F":countF,"Highest":highest,"lowest":lowest,"Average":avg}
    print(res)
grade1=[95,85,76,65,54,89,90,100,45,73]
degree(grade1)
    