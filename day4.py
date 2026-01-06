# Sets , 
# Sets are unordered collections of unique elements, and they are defined using curly braces {} or the set() function.
# Sets do not allow duplicate values and do not maintain any specific order.'

a = {1,3,53,1,5,3,7,5,7}
print(a)

b = {(1,3,2),(7,8,6),3,56,2,334,43}
print(b)

# c = {1,2,3,6,{2,4,6},{7,8,9}}
# print(c)

c = {1,2,"a",True, "Sushant"}
print(c)

print(len(c))

# Set Methods
set1 = {1,2,3,4,5}
set2 = {4,5,6,7,8}

# Union
set3 = set1.union(set2)
print("Union:", set3)
# Intersection
set4 = set1.intersection(set2)
print("Intersection:", set4)
# Difference
set5 = set1.difference(set2)
print("Difference:", set5)
# Symmetric Difference
set6 = set1.symmetric_difference(set2)
print("Symmetric Difference:", set6)
# Add
set1.add(10)
print("After Adding 10 to set1:", set1)
# Remove
set1.remove(2)
print("After Removing 2 from set1:", set1)
# Join
set1.update(set2)
print("After Joining set1 and set2:", set1)

#Concatination of Sets
setA = {"a", "b", "c"}
setB = {1,2,3}
setC = setB ^ setA
print(setC)

import datetime
x = datetime.datetime.now()
print(x)