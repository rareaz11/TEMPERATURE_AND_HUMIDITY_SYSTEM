from gpiozero import LED
from time import sleep
ledBlue= LED(4)
ledRed=LED(25)



def paliIgasiLampice(temp):
    ledBlueT=ledBlue.is_lit
    ledRedT=ledRed.is_lit
    if temp>=20 and temp<=25:
        if ledBlueT==True and ledRedT==False:
            return
        elif ledBlueT==False and ledRedT==True:
            ledBlue.on()
            ledRed.off()
            return
        elif ledBlueT==False and ledRedT==False:
            ledBlue.on()
            return
        elif ledBlueT==True and ledRedT==True:
            ledRed.off()
            return
    elif temp>25:
        if ledBlueT==True and ledRedT==False:
            ledRed.on()
            ledBlue.off()
            return
        elif ledBlueT==False and ledRedT==True:
            return
        elif ledBlueT==False and ledRedT==False:
            ledRed.on()
            return
        elif ledBlueT==True and ledRedT==True:
            ledBlue.off()
            return
    elif temp<20:
        ledBlue.off()
        ledRed.off()
        return
    
def iskljuci():
    print("palim gasenje")
    ledBlue.off()
    ledRed.off()


