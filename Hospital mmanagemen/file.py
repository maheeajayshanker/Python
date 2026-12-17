#list creation 
studs=[]
name=input("Enter the name of the student: ")
name2=input("Enter the name of the student: ")  
name3=input("Enter the name of the student: ")
studs.append(name)  
studs.append(name2)
studs.append(name3)
print(studs)
 #reverse the list
print(studs[::-1]) 
print(studs[0:3])  
#access element
print(studs[2])  
print(studs[0]+studs[1])  
#update list
new=input("Enter the name of the student: ")
studs[0]=new  
print(studs)
 #remove element 
studs.remove(studs[0]) 
print(studs)    
studs.pop()  #remove last element
print(studs)
#extending the list
studs2=[]
name4=input("Enter the name of the student: ")
name5=input("Enter the name of the student: ")
studs2.append(name4)
studs2.append(name5)
studs.extend(studs2)  
print(studs)
studs.clear()  #clear the list

