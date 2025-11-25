mileage_last_time_filled = int(input("Enter the mileage when the car was last filled: "))
current_mileage = int(input("Enter the current mileage: "))
litres_to_fill = int(input("Enter the number of litres needed to fill tank: "))

miles_travelled = current_mileage - mileage_last_time_filled 
gallons_to_fill = litres_to_fill * 0.22
print(miles_travelled / gallons_to_fill)