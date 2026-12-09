import math


x = float(input("enter the cordinate of X:"))
y = float(input("enter the coordinate of Y:"))
speed =float(input("Enter the value of Speed:  m/s"))
distance = float(input("Enter the distance travelled: m"))
direction =float(input("Enter the direction of robot: deg"))

radian = math.radians(direction)

x_mov = distance * math.cos(radian)
y_mov = distance * math.sin(radian)

x_final = x + x_mov
y_final = y + y_mov

if speed <= 0:
    print("Invalid speed: Robot cannot move")
else:
    time = distance / speed
    print(f"Travel time: {time:.2f} seconds")


print("Final X:", round(x_final, 2))
print("Final Y:", round(y_final, 2))



