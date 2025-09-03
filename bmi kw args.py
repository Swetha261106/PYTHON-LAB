def bmi(weight, height,unit="metric"):
	if unit=="metric":
		bmi_value= weight/ (height **2) 
	else:
		bmi_value = 703*weight/ (height **2)
	print(f"BMI({unit})={bmi_value:.2f}")
#Metric: weight in kg, height In meters
bmi(weight = 70, height=1.75)
#Imperal: weight in pounds, height in Inches
bmi(weight = 154, height = 68, unit = "imperal")
