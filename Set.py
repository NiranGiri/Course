nums = {1,2,2,3,4,5,5,6}
#print (len(nums))
#print (nums)

num1 = [1,2,5,3,4,5,5,7,6,7,8,9,10]
set1 = set(num1)
#print(set1)

set2={}
set3 = set()
#print(type(set2))

name1 = {"Ram", "Shyam", "Hari", "Sita", "Gita"}
name2 = {"Ram", "Shyam", "Hari", "Sita", "Gita", "Maya", "Rita"}

#print(name1 | name2)  # union of two sets
#print(name1 & name2)  # intersection of two sets
#print(name1 - name2)  # difference of two sets  
#print(name1 ^ name2)  # symmetric difference of two sets
##print(name2.union(name1))  # union of two sets
#print(name2.intersection(name1))  # intersection of two sets
#print(name2.difference(name1))  # difference of two sets    

momo = {"flour", "meat", "onion"}
kitchen = {"flour", "meat", "onion", "rice", "salt"}

#print (momo <= kitchen)  # checks if momo is subset of kitchen
#print (kitchen.issubset(momo)) # checks if kitchen is subset of momo
#print (kitchen.issuperset(momo)) # checks if kitchen is superset of momo

veg = {"dal", "saag"}
nonveg = {"chicken", "mutton"}
#print(veg.isdisjoint(nonveg))

a = 1
b = a
b = 5
print(b)