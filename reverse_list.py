def reverse_list(l):
  elements=[]
  for i in l:
   elements.append(i[::-1])
  return elements


words=["abc","tuv","xyz"]
print(reverse_list(words))