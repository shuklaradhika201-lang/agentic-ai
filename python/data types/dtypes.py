# in python everything is treated as a obejct
# numbers , string , list[] , tuple () , dictionary {} , set
# file
# boolean : true false
# none
# functions , modules , classes
# advance : decorators , generators , iterators , meta programming 

# when we want to know the methods in a datatype in shell we can opt for dir(variable_name) and it will give u all the methods

# internal working of python

# in python for optimization when two variables have same value then they point to the same reference variable in the memory

# with every reference variable we have a reference_count

# in python we dont have a actual mechanism by whicb we can see the actual avlue of the reference count and it always give one constant value even if u have not used it in the memory

# basically wat happens with the garbage collector in python is suppose we have a reference of a variable but now we changed the value of variable and know the for the following reference of the value in the memory we dont have any variable pointing to it so now garbage collector can collect it 

# but there is a catch the numbers and strings ont get collected by the collector there is a time gap in between because strings and numbers are common so there are chances that the same number or string can come up in future so python save it for future 

# when we do slicing for copying the value like h1=[1,2,3] and hs=h1[:] then h2 will be assigned with the copy fo the h1 h1 and h2 wont point to the same object in the memory so any change in h1 wont be visible in h2 

# basically suppose we create m=[1,2,3] and n=[1,2,3] and then if we check m==n then it will be true because it checks the value but if we do m is n then it will be fase because "is " is used to check the reference varibale in memory

a=10
b=10
print(a is b)

m=[1,2,3]
n=[1,2,3]
print(m is n)

o="k"
p="k"
print(o is p)

# in case of strings and integers it is true and in case of list tuples dicitionary it is false