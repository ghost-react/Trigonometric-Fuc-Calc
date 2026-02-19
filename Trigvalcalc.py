import math 
degree=int(input("Enter the angle in degree: "))
trig=['1.sin','2.cos','3.tan','4.cosec','5.sec','6.cot']
print("Select the trigonometric function you want to calculate: ")
for i in range(1,7):
    print(trig[i-1])
i=int(input("Enter the number of the function you want to calculate: "))
if i==1:
    print(math.sin(math.radians(degree)))
elif i==2:
    print(math.cos(math.radians(degree)))
elif i==3:
        print(math.tan(math.radians(degree)))
elif i==4:
        print(1/math.sin(math.radians(degree)))
elif i==5:
        print(1/math.cos(math.radians(degree)))
elif i==6:
        print(1/math.tan(math.radians(degree)))
else:        
        print("Invalid input")