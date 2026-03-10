myfile=open(r"C:\Users\Sanskriti\OneDrive\Documents\Answer.txt",'r')
while True:
    line=myfile.readline()
    for word in line.split():
        print(word,end="#")   
myfile.close()
