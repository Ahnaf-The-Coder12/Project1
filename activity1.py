file_name = "Sample_File.txt"

f = open(file_name, "r")
print(f.read())
f.close()

f = open(file_name, "w")
f.write("I am a class 8 student and the class monitor. I help the teacher manage student records.")
f.close()

f = open(file_name, "a")
f.write("\nMy favorite subject is ICT.")
f.close()