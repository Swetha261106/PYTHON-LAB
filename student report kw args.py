def student_report (name, grade, subject = "Math",marks = 0):
	print("-----Student Report -----")
	print (f"Name :{name}")
	print (f"Subject:{subject}")
	print (f"Grade:{grade}")
	print (f"Marks: {marks}")
	if marks >=50:
		print("Status: Pass")
	else:
		print("Status: Fail")
print(student_report(name = "Alice", grade = 7, subject = "Science", marks =78))
print(student_report(marks=45,grade = "6th", name = "Bob"))
print(student_report(name= "Charlie", grade = "8th"))