def calculate(amount, tax_rate = 0.05, discount=0):
	tax=amount * tax_rate
	total=amount+discount
	print(f" Amount : {amount}")
	print(f" Tax :{tax}") 
	print(f" Discount : {discount}")
	print(f"Total Bill : {total}\n")
	#keyword arguments in different orders
calculate(amount = 1000,discount=50)
calculate(tax_rate = 0.1, amount = 500)
calculate(amount = 1800)
