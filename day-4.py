# Day 4: Patterns with Loops

# Q1: Print this pattern (right triangle)
# *
# **
# ***
# ****
 
rows=4
for i in range(1,rows+1):
    for j in range(i):
         print("*", end="")
    print()

# Q2: Print this pattern (reverse triangle)
# ****
# ***
# **
# *
rows=4
for i in range(rows,0,-1):
    for j in range(i):
         print("*", end="")
    print()

