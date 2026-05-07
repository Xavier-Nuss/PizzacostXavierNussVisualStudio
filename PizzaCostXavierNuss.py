# This asks how many pizzas the user wants
howmanypizzas = int((input("How many pizzas do you want? ")))
#This calculates the cost of labor
CostofLabor = 0.75 * howmanypizzas
#This calculates the cost of rent
rent = howmanypizzas
#This asks how wide the user wants their pizza to be in inches
sizeininches = int((input("How wide do you want your pizzas diameter to be in inches? ")))
#This calculates the cost of materials
Materials = 0.5 * sizeininches
#This calculates the subtotal
subtotal = CostofLabor + rent + Materials
#This calculates the tax
tax = 0.13 * subtotal
#This calculates the total
total = tax + subtotal
#This prints the total which is round to 2 decimal places
print("You total is $", round(total * 100) / 100)
