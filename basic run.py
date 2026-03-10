import random

fp=[]
l1=[]
l2=[]
l3=[]
l4=[]
l5=[]
l6=[]

############################.F.U.N.C.T.I.O.N._.O.N.E.##########################

def Senior_Class():

    #--------------------------.S.U.B.J.E.C.T.S.-----------------------------#
    
    maj_sub=[]
    ext_sub=[]
    yee=[maj_sub,fp]
    
    #------------------------.S.U.B.J.E.C.T._.I.N.P.U.T.---------------------#
    
    ms=int(input("How many main subjects are there--"))
    f=input("Which is the first period--")
    fp.append(f)
    for i in range(ms-1):
        os=input("Enter Other Main Subjects--")
        maj_sub.append(os)
   
    #------------------------------------------------------#
    esn=int(input("Enter Number of Extra Subjects--"))
    for i in range(esn):
        es=input("Enter Subject--")
        ext_sub.append(es)

    
    #---------------------------.F.I.R.S.T.D.A.Y.----------------------------#
        
    for i in maj_sub:
       l1.append(i)
    rcm=random.choice(maj_sub)
    l1.append(rcm)
    rye=random.choice(yee)
    ryee=random.choice(rye)
    l1.append(ryee)
    rem=random.choice(ext_sub)
    l1.append(rem)
    random.shuffle(l1)
    X1=print(fp+l1)
    l1.clear()
    

    #-------------------------_.S.E.C.O.N.D._.D.A.Y._------------------------#
        
    for i in maj_sub:
       l2.append(i)
    rcm=random.choice(maj_sub)
    l2.append(rcm)
    rye=random.choice(yee)
    ryee=random.choice(rye)
    l2.append(ryee)
    rem=random.choice(ext_sub)
    l2.append(rem)
    random.shuffle(l2)
    X2=print(fp+l2)
    l2.clear()

    #-------------------------_.T.H.I.R.D._.D.A.Y._--------------------------#
        
    for i in maj_sub:
       l3.append(i)
    rcm=random.choice(maj_sub)
    l3.append(rcm)
    rye=random.choice(yee)
    ryee=random.choice(rye)
    l3.append(ryee)
    rem=random.choice(ext_sub)
    l3.append(rem)
    random.shuffle(l3)
    X3=print(fp+l3)
    l3.clear()

      
    #-------------------------_.F.O.U.R.T.H._.D.A.Y._------------------------#
        
    for i in maj_sub:
       l4.append(i)
    rcm=random.choice(maj_sub)
    l4.append(rcm)
    rye=random.choice(yee)
    ryee=random.choice(rye)
    l4.append(ryee)
    rem=random.choice(ext_sub)
    l4.append(rem)
    random.shuffle(l4)
    X4=print(fp+l4)
    l4.clear()


     
    #-------------------------_.F.I.F.T.H._.D.A.Y._--------------------------#
        
    for i in maj_sub:
       l5.append(i)
    rcm=random.choice(maj_sub)
    l5.append(rcm)
    rye=random.choice(yee)
    ryee=random.choice(rye)
    l5.append(ryee)
    rem=random.choice(ext_sub)
    l5.append(rem)
    random.shuffle(l5)
    X5=print(fp+l5)
    l5.clear()

    
    #-------------------------_.S.I.X.T.H._.D.A.Y._--------------------------#
        
    for i in maj_sub:
       l6.append(i)
    rcm=random.choice(maj_sub)
    l6.append(rcm)
    rye=random.choice(yee)
    ryee=random.choice(rye)
    l6.append(ryee)
    rem=random.choice(ext_sub)
    l6.append(rem)
    random.shuffle(l6)
    X6=print(fp+l6)
    l6.clear()
    

print("ENTER DETAILS FOR Senior class is",)
Senior_Class()


