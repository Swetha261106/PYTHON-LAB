student=[]
student.append ("Swetha")
student.append("Ilas")
student.append("Niha")
student.append ("Yash")
for i in student: 
	print(i)
student.insert(1,"Mathu")
print(student)
student.remove("Yash")
print(student)
student.sort()
print (student)
for i in student:
	print(i)
a=input("Enter the name: ")
for i in student:
	if i==a:
		print("The name is present in the list")
	else:
		print("The name is not peresent in the list")
	break
