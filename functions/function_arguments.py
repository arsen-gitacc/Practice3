def my_function4(name = "friend"):
  print("Hello", name)

def my_function3(fname, lname):
  print(fname + " " + lname)

def my_function2(name): # name is a parameter
  print("Hello", name)

def my_function(fname):
  print(fname + " Refsnes")

my_function("Emil")
my_function("Tobias")
my_function("Linus")
my_function2("Emil") # "Emil" is an argument
my_function3("Emil", "Refsnes")