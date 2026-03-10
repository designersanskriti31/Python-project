from tkinter import *
from tkinter import ttk
import random
from datetime import datetime
import tkinter.messagebox

class TimeTable:
    def __init__(self,root):
        self.root=root
        self.root.title("TimeTable Management System")
        self.root.geometry("1450x850")
        self.root.configure(background='powderblue')

        def iExit():
            iExit=tkinter.messagebox.askyesno("Library Management System", "Confirm if you want to exit")
            if iExit>0:
                root.destroy()
                return
        def _class():
            if self.txtCLASSID>8:
                x=Senior_Class()
            if self.txtCLASSID<=8:
                x=Junior_Class()
            else:
                try:
                    _class()
                except TypeError:
                    print("Please enter only numbers")
                    
                
        fp=[]
        l1=['MONDAY',]
        l2=['TUESDAY',]
        l3=['WEDNESDAY',]
        l4=['THURSDAY']
        l5=['FRIDAY',]
        l6=['SATURDAY',]   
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
                listdata.append(X1)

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
                listdata.append(X2)
           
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
                listdata.append(X3)
              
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
                listdata.append(X4)

             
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
                listdata.append(X5)
            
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
                listdata.append(X6)
        def Junior_Class():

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

           #------------------------------------------------------------------------#

            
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
                Y1=print(fp+l1)
                listdata.append(Y1)
           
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
                Y2=print(fp+l2)
                listdata.append(Y2)
           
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
                Y3=print(fp+l3)
                listdata.append(Y3)
                  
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
                Y4=print(fp+l4)
                listdata.append(Y4)

             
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
                Y5=print(fp+l5)
                listdata.append(Y5)
            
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
                Y6=print(fp+l6)
                listdata.append(Y6)


    

        def _table_():
            listdata=[["Day/PeriodI,II,III,IV,V,VI,VII,VIII"],
                      
                       ]
            totalrow=len(listdata)
            totalcolumn=len(listdata[0])
            for i in range(totalrow):
                for j in range(totalcolumn):
                    self.e=Entry(self.FrameDetailLEFT , width=12,font=('arial',12,'bold'))
                    self.e.grid(row=i,column=j)
                    self.e.insert(END,listdata[i][j])
                
            totalrow=len(listdata)
            totalcolumn=len(listdata[0])
#===============Frame=================================================================================================================================
        MainFrame = Frame(self.root)
        MainFrame.grid()

        TitleFrame = Frame(MainFrame, padx=20,bd=20,relief=RIDGE)
        TitleFrame.pack(side=TOP)
            
        self.lblTitle=Label(TitleFrame,width=39,font=('arial',40,'bold'),text="\tTimeTable Management System\t",padx=12)
        self.lblTitle.grid()
            
        ButtonFrame = Frame(MainFrame,width=1350, height=75, padx=20,bd=20,relief=RIDGE)
        ButtonFrame.pack(side=BOTTOM)

        FrameDetail = Frame(MainFrame,width=1350, height=100, padx=20,bd=20,relief=RIDGE)
        FrameDetail.pack(side=BOTTOM)

        DataFrame = Frame(MainFrame,width=1300, height=400, padx=20,bd=20,relief=RIDGE)
        DataFrame.pack(side=BOTTOM)

        DataFrameLEFT = LabelFrame(DataFrame,width=800, height=300, padx=20,bd=10,relief=RIDGE, font=('arial',12,'bold'),text="TimeTable Info:",)
        DataFrameLEFT.pack(side=LEFT)

        DataFrameRIGHT = LabelFrame(DataFrame,width=450, height=300, padx=20,bd=10,relief=RIDGE, font=('arial',12,'bold'),text="Details:",)
        DataFrameRIGHT.pack(side=RIGHT)

#==========TIMETABLE WIGET=========================================================
        self.lblCLASSID=Label(DataFrameLEFT,font=('arial',12,'bold'), text="CLASS:",padx=2,pady=2,)
        self.lblCLASSID.grid(row=0,column=0,sticky=W)
        self.txtCLASSID=Entry(DataFrameLEFT,font=('arial',12,'bold'),  width=25,)
        self.txtCLASSID.grid(row=0,column=3)


        self.lblLabel= Label(FrameDetail,font=('arial',10, 'bold'),)
        self.lblLabel.grid()
        self.FrameDetailLEFT=Text(FrameDetail,font=('arial',12,'bold'),width=15,height=6, padx=0, pady=0,)
        self.FrameDetailLEFT.grid()
        

#==========================================Button=============================================================================================================
        self.btnDisplayData=Button(ButtonFrame,text='Display Data',font=('arial',12,'bold'),width=30, bd=4, )
        self.btnDisplayData.grid(row=0,column=0)

        self.btnDelete=Button(ButtonFrame,text='Delete',font=('arial',12,'bold'),width=30, bd=4, )
        self.btnDelete.grid(row=0,column=1)

        self.btnReset=Button(ButtonFrame,text='Reset',font=('arial',12,'bold'),width=30, bd=4, )
        self.btnReset.grid(row=0,column=2)
        
        self.btnExit=Button(ButtonFrame,text='Exit',font=('arial',12,'bold'),width=30, bd=4, command=iExit)
        self.btnExit.grid(row=0,column=3)

#for creating window======================================================    
if __name__ =='__main__':
    root=Tk()
    application= TimeTable(root)
    root.mainloop()
