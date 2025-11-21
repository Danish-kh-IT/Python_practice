class A:
  def class_a_method(self):
    return "I\'m just a class A method"
  
  
  def hello(self):
    return "hello from a class A"
  
  
class b:
  def class_b_method(self):
    return "I\'m just a class b method"
  
  
  def hello(self):
    return "hello from a class b"
  


class C(A,b):
  pass


instance_c=C()

# print(instance_c.class_a_method())
# print(instance_c.class_b_method())

print(instance_c.hello()) 