totalArea = 0
numberOfWalls = int(input("Enter the number of walls to paint: "))
while numberOfWalls != 0:
    height, width = [int(i) for i in input("Enter the height and width of the wall in metres: ").split(" ")]
    totalArea += (height * width)
    numberOfWalls -= 1
unpaintableHeight, unpaintableWidth = [int(i) for i in input("Enter the height and width of unpaintable area: ").split(" ")]
litresNeeded = (totalArea - (unpaintableHeight * unpaintableWidth)) / 11
print(litresNeeded)