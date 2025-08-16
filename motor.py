import os
os.system("sudo pigpiod")
import time
from gpiozero import AngularServo
from gpiozero.pins.pigpio import PiGPIOFactory
myfactor= PiGPIOFactory()
pokretGpio=18
SERVO_DELAY=0.05
myCorrection=0
maxP=(2.5+myCorrection)/1000
minP=(0.5-myCorrection)/1000
servo=AngularServo(pokretGpio,min_angle=0, 
max_angle=90, min_pulse_width=minP,
max_pulse_width=maxP, pin_factory=myfactor)

def pokreniMotor():
    for angle in range(0,91,1):
        servo.angle=angle
        time.sleep(SERVO_DELAY)
def ugasiMotor():
    for angle in range(90,-1,-1):
        servo.angle=angle
        time.sleep(SERVO_DELAY)
        

def ugasiProces():
    servo.close()
    os.system("sudo killall pigpiod")
    print("Gasim program")

