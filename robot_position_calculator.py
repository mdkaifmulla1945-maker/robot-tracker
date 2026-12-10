import math


x = float(input("enter the cordinate of X:"))
y = float(input("enter the coordinate of Y:"))
speed =float(input("Enter the value of Speed:  m/s"))
distance = float(input("Enter the distance travelled: m"))
direction =float(input("Enter the direction of robot: deg"))

    
if speed <= 0:
    print("Invalid speed: Enter a value greater than 0")

elif distance < 0:
    print("Invalid distance: Enter a value of 0 or more")

elif direction < 0 or direction > 360:
    print("Invalid direction: Enter a value in range 0 or 360")

   
else:
     print("Valid inputs. Robot can move.")

     time = distance / speed

     print(f"Travel time: {time:.2f} seconds")

     radian = math.radians(direction)

     x_mov = distance * math.cos(radian)
     y_mov = distance * math.sin(radian)

     x_final = x + x_mov
     y_final = y + y_mov

     print("Final X:", round(x_final, 2))
     print("Final Y:", round(y_final, 2))



