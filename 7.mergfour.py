d1={'ali1':90,'mohamed1':80,'essam1':70}
d2={'ali2':85,'hamdy1':70,'essam2':60}
d3={'ali3':95,'mohamed2':75,'sara1':65}
d4={"ali4":100,'lina1':80,'sara2':70}
d={}
for i in (d1,d2,d3,d4):
    d.update(i)
print(d)