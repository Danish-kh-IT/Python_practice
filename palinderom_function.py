def palindrom(a):
  if a==a[::-1]:
    return True
  return False

print(palindrom("madam"))
print(palindrom("horse"))