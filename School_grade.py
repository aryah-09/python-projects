maths = float(input())
physics = float(input())
science = float(input())
hindi = float(input())
english = float(input())
sum = maths+physics+science+hindi+english


print("Total = ",sum)
print("Percentage = ",sum/5,"%")
if sum/5>90:
 print("A+")
elif sum/5>80:
 print("A")
elif sum/5>70:
 print("B")
elif sum/5>60:
 print("C")
else:
 print("Fail")
if sum/5>60:
 print("PASS")
