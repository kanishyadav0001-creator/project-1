x = int(input("Enter Value of x: "))
y = int(input("Enter Value of y: "))
z = int(input("Enter Value of z: "))

if x > y:
    x, y = y, x
if x > z:
    x, z = z, x
if y > z:
    y, z = z, y

print("Values in ascending order:")
print("Value of x:", x)
print("Value of y:", y)
print("Value of z:", z)