fp=open(r"C:\Users\Sanskriti\OneDrive\Documents\Answer.txt",'r')
vl=['a','e','i','o','u']
k=fp.read()

vcount=0
ccount=0
ucount=0
lcount=0
for ch in k:
    if (ch.islower()):
        lcount+=1
    elif(ch.isupper()):
        ucount+=1
    ch=ch.lower()
    if ch in vl:
        vcount+=1

    elif (ch not in vl):
        ccount+=1

print("Occurence of vowels",vcount)
print("Occurence of consonants",ccount)
print("Occurence of lowercase",lcount)
print("Occurence of uppercase",ucount)

fp.close()
