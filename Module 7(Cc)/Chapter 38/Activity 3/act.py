print("Welcome to the program BMI checker")

height = float(input("Enter your height: "))
weight = float(input("Enter your weight: "))

bmi = (height/(weight/100)**2)

print("Your bmi is: ", bmi)

if bmi <= 18.4:
    print("Take care of your self you are under weight")
elif bmi == 24.9:
    print("Your healthy")
elif bmi >= 29.9:
    print("Your over weight")
elif bmi >= 34.9:
    print("Your severaly over weight")
elif bmi == 39.9:
    print("Your obesity")
else:
    print("Your healthy and fit")

