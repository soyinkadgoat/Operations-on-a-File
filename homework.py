readfile = open("homework.txt", "r")
print("Readable File")
print(readfile.read())
readfile.close()

writefile = open("homework.txt", "w")
print("Editable File")
writefile.write("This file has been edited")
writefile.close()