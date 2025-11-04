from machine import Pin
import time

led = Pin(10, Pin.OUT)

while True:
    led.value(1)
    print("LED Encendido")
    time.sleep(3)
    led.value(0)
    print("LED Apagado")
    time.sleep(2)