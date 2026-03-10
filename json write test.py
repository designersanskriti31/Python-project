import json

# arr_of_id_by_user = [1, 2, 3]
# arr_of_wallet_amount = [100, 3400, 200]
# with open('file_new.json', 'w') as file:
#     json.dump([{'user': id, 'wallet amount': amount} for id, amount in zip(arr_of_id_by_user, arr_of_wallet_amount)], file)


# import json
 
# Data to be written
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
    
    

print("ENTER DETAILS FOR Senior class is",)
Senior_Class()

sub = {"Monday": fp+l1,
    "Tuesday": fp+l2,
    "Wednesday": fp+l3,
    "Thursday": fp+l4,
    "Friday":fp+l5}

dictionary = {"lessons": sub,
              "calls": [
        "8:00-8:45",
        "8:55-9:40",
        "9:50-10:35",
        "10:50-11:35",
        "11:45-12:30",
        "12:40-13:25",
        "13:35-14:20",
        "14:35-15:20"
    ],
    "calls Fri": [
        "8:00-8:40",
        "8:50-9:30",
        "9:40-10:20",
        "10:35-11:15",
        "11:25-12:05",
        "12:15-12:55",
        "13:05-13:45",
        "14:00-14:40"
    ]
   
}
 
# Serializing json
json_object = json.dumps(dictionary, indent=4)
 
# Writing to sample.json
with open("sample.json", "w") as outfile:
    outfile.write(json_object)