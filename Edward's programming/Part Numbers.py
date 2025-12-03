part_Number = input("Enter part number: ")
old_parts = 0
while len(part_Number) != 4:
    print("Invalid part number, re-enter:")
    part_Number = input()
while part_Number != "9999":
    if part_Number[3] == "6" or part_Number[3] == "7" or part_Number[3] == "8":
        old_parts += 1
    part_Number = input("Enter part number: ")
print("The number of old parts is "+str(old_parts))