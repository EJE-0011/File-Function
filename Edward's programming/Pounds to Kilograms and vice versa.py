choice = input("Convert from kilo to pound (kg-p) or pound to kilo (p-kg): ")
if choice == "kp":
    kilo = int(input("Input the weight in kilograms: "))
    print(kilo * 2.20462)
else:
    pound = int(input("Input the weight in pounds: "))
    print(pound * 0.45359237)