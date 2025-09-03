maths={"Swe","Ilas","Niha","Yash","Mathu"}
cs={"Ilas","Nethra","Rith","Niha"}
print("Students who are chosen both subjects:",maths.intersection(cs))
print("Students who are chosen either maths or cs:",maths.symmetric_difference(cs))
print("Students who are chosen maths alone:",maths.difference(cs))
print("Students who are chosen CS alone:",cs.difference(maths))
maths.add("Tharshini")
print(maths)
