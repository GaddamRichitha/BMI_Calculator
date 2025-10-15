Name = input("Enter your name:")
Weight = int(input("Enter your weight in pounds:"))
Height = int(input("Enter your height in inches:"))
BMI = (Weight*703)/(Height*Height)
print(BMI)
if BMI>0:
    if(BMI<18.5):
        print(Name +", you are underweight.")
    elif(BMI<=24.9):
        print(Name +", you are normalweight.")
    elif(BMI<29.9):
        print(Name +", you are overweight.")
    elif(BMI<34.9):
        print(Name +", you are obese.")
    elif(BMI<39.9):
        print(Name +", you are Severely obese.")
    else:
        print(Name +", you are morbidly obese.")
else:
    print("Enter valid input")