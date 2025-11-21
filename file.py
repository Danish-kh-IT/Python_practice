file=open("myfile.txt","w")

file.write("Hello Python")

file.close()
print("Data written successfully!")

file=open("myfile.txt","r")
content=file.read()
file.close()
print("File content is:",content)


file=open("myfile.txt","a")
file.write("\nLearning Python is fun")
file.close()

file=open("myfile.txt","r")
content1=file.read()
file.close()
print(content1)
 
print("---"*30)

# Step 1: Write 5 names to file
file = open("names.txt", "w")
file.write("Ali\n")
file.write("Sara\n")
file.write("Danish\n")
file.write("Ayesha\n")
file.write("Azan\n")
file.close()

print("Names written successfully!")

# Step 2: Read names line by line
file = open("names.txt", "r")
for line in file:
    print(line.strip())   # strip() removes \n
file.close()

print("--"*30)
# Step 1: Open file in read mode
file = open("names.txt", "r")

# Step 2: Loop through each line
for line in file:
    line = line.strip()  # remove newline
    if line:             # ensure line is not empty
        print(line[0])   # print first character

file.close()
