#prompt user for input
num_packages = int(input("Enter the # of packages to ship:"))

shippingMethod = input("Enter s for standard, e for express:")

#cost
standard_ship = 10
express_ship = 15

#calculate shipping cost
if shippingMethod == 's':
    total_cost = standard_ship * num_packages
    print(f"Total cost: ${total_cost: .1f}")

elif shippingMethod == 'e':
    total_cost = express_ship * num_packages
    print(f"Total cost: ${total_cost: .1f}")

else:
    print("Not a valid shipping method. Please enter either 's' or 'e' ")