#area of rectangle 

a = int(input("Enter length of rectangle: "))
b = int(input("enter breadth of rectangle:"))
c = a * b
print("Area of Rectangle is: ", c)


#area of circle

r = int(input("enter the radius of circle:"))
area = 3.14 * r * r
print("Area of Circle is: ", area)


#Area of Cubiod
l = int(input("Enter length of cuboid: "))
b = int(input("Enter breadth of cuboid: "))
h = int(input("Enter height of cuboid: "))
area_cubiod = 2 *(l*b + b*h + h*l)
print("Area of Cubiod is: ", area_cubiod)

#Area of Cube

l1 = int(input("Enter length of cube: "))
area_cube = 6 * (l1 * l1)
print("Area of Cube is: ", area_cube)


# Area of Curved Surface area of Cylinder 
r1 = int(input("Enter radius of cylinder: "))
h1 = int(input("Enter height of cylinder: "))
csa_cylinder = 2 * 3.14 * r1 * h1
print("Curved Surface Area of Cylinder is: ", csa_cylinder)


# Area of Total Surface area of Cylinder 
r2 = int(input("Enter radius of cylinder: "))
h2 = int(input("Enter height of cylinder: "))
tsa_cylinder = 2 * 3.14 * r2 * (h2 + r2)
print("Total Surface Area of Cylinder is: ", tsa_cylinder)


#Area of CSA of a cone
r3 = int(input("Enter radius of cone: "))
l2 = int(input("Enter slant height of cone: "))
csa_cone = 3.14 * r3 * l2
print("Curved Surface Area of Cone is: ", csa_cone)


#Area of TSA of a right circular  cone
r4 = int(input("Enter radius of cone: "))
l3 = int(input("Enter slant height of cone: "))
tsa_cone = 3.14 * r4 * (l3 + r4)
print("Total Surface Area of Cone is: ", tsa_cone)

#Tsa od sphere
r5 = int(input("Enter radius of sphere: "))
tsa_sphere = 4 * 3.14 * r5 * r5
print("Total Surface Area of Sphere is: ", tsa_sphere)

# Volume of Cuboid
l4 = int(input("Enter length of cuboid: "))
b4 = int(input("Enter breadth of cuboid: "))
h4 = int(input("Enter height of cuboid: "))
volume_cuboid = l4 * b4 * h4
print("Volume of Cuboid is: ", volume_cuboid)

# Volume of Cube
l5 = int(input("Enter length of cube: "))
volume_cube = l5 * l5 * l5
print("Volume of Cube is: ", volume_cube)

# Volume of Cylinder
r6 = int(input("Enter radius of cylinder: "))
h6 = int(input("Enter height of cylinder: "))
volume_cylinder = 3.14 * r6 * r6 * h6
print("Volume of Cylinder is: ", volume_cylinder)

# Volume of Cone
r7 = int(input("Enter radius of cone: "))
h7 = int(input("Enter height of cone: "))
volume_cone = (1/3) * 3.14 * r7 * r7 * h7
print("Volume of Cone is: ", volume_cone)

# Volume of Sphere
r8 = int(input("Enter radius of sphere: "))
volume_sphere = (4/3) * 3.14 * r8 * r8 * r8
print("Volume of Sphere is: ", volume_sphere)

#perimeter of rectangle
l9 = int(input("Enter length of rectangle: "))
b9 = int(input("Enter breadth of rectangle: "))
perimeter_rectangle = 2 * (l9 + b9)
print("Perimeter of Rectangle is: ", perimeter_rectangle)

# Area of rectangle u
l10 = int(input("Enter length of rectangle: "))
b10 = int(input("Enter breadth of rectangle: "))
area_rectangle = l10 * b10
print("Area of Rectangle is: ", area_rectangle)

#Area of Triangle
b11 = int(input("Enter base of triangle: "))
h11 = int(input("Enter height of triangle: "))
area_triangle = 1/2 * (b11 * h11)
print("Area of Triangle is: ", area_triangle)


