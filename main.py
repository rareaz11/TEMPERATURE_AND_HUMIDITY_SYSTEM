import Adafruit_DHT
import time
import motor
from gpiozero import LED
from ledTest import paliIgasiLampice,iskljuci

SENSOR_TYPE=Adafruit_DHT.DHT11
GPIO_LINIJA_2=17
aktiviran=False
try:
    while True:
        vla, temp= Adafruit_DHT.read(SENSOR_TYPE,GPIO_LINIJA_2)
        print(f"Vlaznost: {vla}, a temperatura: {temp}")
        if temp is None and vla is None:
            print("greska pri ispisu temperature i vlaznosti")
        else:    
            paliIgasiLampice(temp)
            if vla>=50 and aktiviran==False:
                motor.pokreniMotor()
                print("vece od 50")
                aktiviran=True
            elif vla<50 and aktiviran==True:
                motor.ugasiMotor()
                print("manje od 50")
                aktiviran=False
                
        
        time.sleep(10)
        
except Exception as e:
    print(e)
    
finally:
    iskljuci()
    motor.ugasiProces()