 #Taking an input from user
sentence=input("Enter the Sentence: ")

#display length  of sentence
print("Total characters:", len(sentence))

 #removing spaces here from sentence
words=sentence.split() 
print("Total number of words:", len(words))  #count a number of words in sentence

#display in Uppercase sentence
print("Sentence in all uppercase:", sentence.upper())

#display in Lowercase sentence

print("Sentence in all lowercase:", sentence.lower())

#check if sentence length less than 5 or not 
if len(sentence) >= 5:
    print("First 5 characters:", sentence[:5]) #print first 5 characters
    print("Last 5 characters:", sentence[-5:]) #print last 5 characters
else:
    print("The sentence is too short to show 5 characters.")

#check here this keyword present in sentence or not eg"python"
key = "Python"
if key.lower() in sentence.lower():
    print(f"The sentence contains the keyword '{key}'.")
else:
    print(f"The sentence does not contain the keyword '{key}'.")