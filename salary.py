def salary(Basic, hra=0.2, da = 0.1):
    hra_amount=Basic * hra
    da_amount = Basic * da
    total_salary= Basic + hra_amount+da_amount 
    return total_salary
print("Salary with default HRA and DA:" ,salary(30000))
print ("With custom HRA and default DA:",salary (50000,0.3))
print("Salary with custom HRA and DA:",salary (60000, 0.4,0.2))
