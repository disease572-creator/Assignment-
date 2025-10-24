sideA = float(input("enter the length of side A:"))
sideB = float(input("enter the length of side B:"))
sideC = float(input("enter the length of side C:"))
if sideA == sideB == sideC:
  print("the triangle is equilateral.")
elif sideA == sideB or sideB == sideC or sideA == sideC:
  print("the triangle is isosceles.")
else:
  print("the triangle is scalene.")