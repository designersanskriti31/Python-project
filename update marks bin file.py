import pickle
student_data={}

no_of_students=int(input("Enter no of students: "))
file=open("student0.dat","ab")
for i in range(no_of_students):
    student_data["RollNo"]=int(input("Enter roll no: "))
    student_data["Name"]=input("Enter Student name: ")
    student_data["Marks"]=float(input("Enter Student Marks: "))
    pickle.dump(student_data,file)
    student_data={}
file.close()
file=open("student0.dat","rb")
try:
    while True:
        student_data=pickle.load(file)
        print(student_data)
except EOFError:
    file.close()

found=False
roll_no=int(input("enter the roll no to search: "))
file=open("student0.dat","rb+")
try:
    while True:
        pos=file.tell()
        student_data=pickle.load(file)
        if(student_data["RollNo"])==roll_no:
            student_data["Marks"]=float(input("Enter marks to be updated: "))
            file.seek(pos)
            pickle.dump(student_data,file)
            found=True
except EOFError:
    if(found==False):
        print("Roll no not found Please Try Again")
    else:
        print("Student marks updated successfully")
    file.close()

file=open("student0.dat","rb")
try:
    while True:
        student_data=pickle.load(file)
        print(student_data)
except EOFError:
    file.close()
