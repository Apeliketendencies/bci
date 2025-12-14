import serial
import numpy as np

# Open the reader end of your socat pair
ser = serial.Serial(port='/dev/pts/4', baudrate=115200)

buffer = []

while True:
    try:
        line = ser.readline().decode('utf-8').strip()
        if not line:
            continue
        values = [float(x) for x in line.split(',')]
        buffer.append(values)

        if len(buffer) > 256:
            buffer.pop(0)

        print("Ch1 avg:", np.mean([row[0] for row in buffer]))
    except ValueError:
        print("Malformed line:", line)
    except Exception as e:
        print("Error:", e)
        break
