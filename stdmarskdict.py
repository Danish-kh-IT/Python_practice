#Q1. Ek dictionary banao students ke naam aur marks ke saath, aur sab students ke marks print karo.
students={
  "Ali":88,
  "Zain":77,
  "Raza":55,
  "Habeeb":66
}

for name,marks in students.items():
  print(f"{name} has scored {marks} marks")
  
  
#Q2. Dictionary me ek student add karo aur updated dictionary print karo.

adding=students["Azan"]=48
print(students) 

#Q3. Dictionary me se ek student ka marks update karo.

updating=students["Habeeb"]=99

print(students)

#Q4. Dictionary me se sab students ke names print karo.
for name in students.keys():
  print(name)