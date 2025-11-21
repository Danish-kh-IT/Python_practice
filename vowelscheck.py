def vowels_check(text):
  vowels="aeiouAEIOU"
  count=0
  for char in text:
    if char in vowels:
      count+=1
  return count


String=input("Enter a string: ")
print(f"Number of vowels in '{String}' is {vowels_check(String)}")