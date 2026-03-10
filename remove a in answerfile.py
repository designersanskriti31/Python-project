myfile = open(r"C:\Users\Sanskriti\OneDrive\Documents\Answer.txt", "r")
newfile = open("nswer.txt", "w")
line=" "
while line:
    line=myfile.readline()
    if 'a' not in line:
        newfile.write(line)

myfile.close()
newfile.close()             

print("Newly created file contains-")
newfile =open("nswer.txt", "r")
line=' '
while line:
    line=newfile.readline()
    print(line)
newfile.close()
