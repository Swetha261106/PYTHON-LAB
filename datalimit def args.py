def datausage(name, data_used, limit = 2):
    if data_used>limit:
        print(name, "Your limit got exceeded!!!!")
    else:
        print (name, "Your limit not exceeded")
datausage("Swetha",2.5,3)
