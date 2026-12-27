print("Welcome")

average = (10 + 20 + 30) / 3

if average > 10 and average > 20 and average > 30:
    print("The average speed is ")
elif average > 10 and average > 20:
    print("1st and 2nd cyclist are faster than the 3rd cyclist")
elif average > 10 and average > 30:
    print("1st and 3rd cyclist is faster than 2nd cyclist")
elif average > 20 or average > 30:
    print("2nd and 3rd cyclist is faster then the 1st cycist")
else:
    print("The cyclist has no average speed")
