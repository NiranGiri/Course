student = ("Ram", (2008, 5, 14), ["Maths"])

#print(student[1])       # (2008, 5, 14)​ # Only the tuple is locked.​
#print(student[1][0])    # 2008  the year​ # The list inside can still change:​

student[2].append("Art")
#print(student) # ('Ram', (2008, 5, 14), ['Maths', 'Art'])​

detail = ("Ram", (2003,5 , 5), "kathmandu", ["Maths"]) 
print(detail[0])
print(detail[1])
print(detail[1][2])
print(detail[:3])

