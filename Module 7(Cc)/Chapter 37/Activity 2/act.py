print("Welcome to currencies calculation")

amount = int(input("Enter the amount: "))
#100, 50, 10, 1

curr1 = amount//100
curr2 = (amount%100)//50
curr3 = ((amount%100)%50)//10
curr4 = ((amount%100)%50)%10

print("The amount entered", amount, "The currencies will be (100 notes, 50 notes, 1 coin)", curr1, curr2, curr3, curr4)