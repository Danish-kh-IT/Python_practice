# Step 1: Create students.txt with sample data
with open("students.txt", "w") as file:
    file.write("Ali,20,85\n")
    file.write("Zara,19,92\n")
    file.write("Hassan,21,78\n")
    file.write("Hina,22,88\n")
    file.write("Omar,20,67\n")   

print("students.txt created successfully!")

# Step 2: Read the file and filter students with marks > 80
top_students = []
with open("students.txt", "r") as file:
    for line in file:
        name, age, marks = line.strip().split(",")
        if int(marks) > 80:
            print(f"Top Student: {name} ({marks})")
            top_students.append(name)

# Step 3: Write top students to a new file
with open("top_students.txt", "w") as file:
    for student in top_students:
        file.write(student + "\n")

print("top_students.txt created successfully!")
