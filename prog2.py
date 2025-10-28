#2.find area
import math
def area_rectangle(length,breadth):
    return length*breadth
def area_square(side):
    return side**2
def area_circle(radius):
    return math.pi*radius**2
def area_triangle(base,height):
    return 0.5*base*height
print("area calculator")
print("1.rectangle")
print("2.square")
print("3.circle")
print("4.triangle")
choice=int(input("enter your choice"))
if choice==1:
    l=float(input("enter length:"))
    b=float(input("enter breadth:"))
    print("area of rectangle:",area_rectangle(l,b))

elif choice==2:
    s=float(input("enter side:"))
    print("area of square:",area_square(s))

elif choice==3:
    r=float(input("enter radius:"))
    print("area of circle:",area_circle(r))

elif choice==4:
    base=float(input("enter base:"))
    height=float(input("enter height:"))
    print("area of triangle:",area_triangle(base,height))
else:
    print("invalid choice!")    
