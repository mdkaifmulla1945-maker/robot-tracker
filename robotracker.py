battery = float(input("battery of the bot:"))
speed = float(input("spped of the bot:"))
distance= float(input("the distance traveled:"))
angle = float(input("the angle of direction:"))

def direction():
 if angle == 90:
  print("bot is moving forward")
 elif angle > 90:
    print ("bot is moving right")
 else: 
  print("moving left")  


def batteryalert():
 if battery <= 20:
   print("low power need charge")
 elif battery <= 50:
   print("mid battery level")
 else: 
  print("full mode on")



def time_travelled():
    if speed <= 0:
        print("Robot is not moving")
        return

    time = distance / speed

    print(f"Time taken to travel {distance} metres: {time:.2f} seconds")


time_travelled()
batteryalert()
direction()
 

