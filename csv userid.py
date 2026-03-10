import csv
al=['id','passwd']
a=[["userid1","passwd1"],["userid2","passwd2"],["userid3","passwd3"],["userid4","passwd4"]]
b=input("Enter username:")
myfile=open(r"sample.csv", "w+", newline="\r\n")
myfile1=csv.writer(myfile)
myfile1.writerow(al)
myfile1.writerows(a)
myfile.seek(0)
myfile2=csv.reader(myfile)
for i in myfile2:
    if i[0]==b:
        print("The password is",i[1])
myfile.close()
