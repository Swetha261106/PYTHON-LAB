n= [ 4,6,1,3,8,9,2]
e= list(map(lambda n:n%2==0, n))
print (e)

v = [4, 6, 1, 3, 8, 9, 2]
k = list (sorted (v))
print(k)

m = [4, 6, 1, 3,8, 9, 2]
l=list (sorted (m, reverse = True))
print(l)


a = ["Apple", "Orange", "Banana", "Grape"]
b= list (sorted (a))
print (b)

a= ["Kiwi", "Apple", "Orange", "Banana", "Grape", "Watermelon", "Jack-fruit"]
e = list (sorted(a, key = len))
print (e)
