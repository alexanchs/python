import math

maxX, maxY = 2, 2
minX, minY = -2, -2

x = int(input("Введите координату Х: "))
y = int(input("Введите координату Y: "))
isCoordinate = (abs(x)/2) + (abs(y)/2) < 1
if isCoordinate == True:
    print(f"Точка с координатами ({x}, {y}) принадлежит этой фигуре.")
else:
    print(f"Точка с координатами ({x}, {y}) не принадлежит этой фигуре.")