
trip_type = input("which type of trip will you like to take? ")
trip_cost = int(input("how much are you expecting to spend for the trip: "))

discount = trip_type == "business" and trip_cost >= 1200

print("customer receives a discount:", discount)
