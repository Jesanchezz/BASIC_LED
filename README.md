# Control de LED con MicroPython usando Raspberry Pi Pico

## Descripción del Proyecto

Este proyecto simple utiliza una placa **Raspberry Pi Pico** y MicroPython para controlar un **LED** conectado a una resistencia de **220 ohmios**. El código enciende el LED después de un retraso de **4 segundos** y lo apaga después de **2 segundos**. 

## Requisitos

- Raspberry Pi Pico
- LED
- Resistencia de 220 ohmios
- WokWi o entorno de desarrollo compatible con MicroPython
- Cable USB para conectar la Raspberry Pi Pico a tu ordenador

## Esquema de Conexión

1. Conecta el ánodo (pierna larga) del LED al pin GPIO de tu Raspberry Pi Pico (por ejemplo, GPIO 10).
2. Conecta el cátodo (pierna corta) del LED a una terminal de la resistencia de 220 ohmios.
3. Conecta la otra terminal de la resistencia a GND1 (tierra) de la Raspberry Pi Pico.

## Código

Aquí está el código en MicroPython para hacer que el LED parpadee:

```python
from machine import Pin
import time

# Configura el pin GPIO donde está conectado el LED
led = Pin(10, Pin.OUT)

# Bucle principal
while True:
    led.value(1)   # Enciende el LED
    time.sleep(4)  # Dura 4 segundos encendido
    led.value(0)   # Apaga el LED
    time.sleep(2)  # Se mantiene por 2 segundo apagado el LED