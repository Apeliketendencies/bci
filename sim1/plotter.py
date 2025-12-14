import serial
import numpy as np
import pyqtgraph as pg
from PyQt5 import QtWidgets, QtCore

app = QtWidgets.QApplication([])

# --- Serial setup ---
ser = serial.Serial(port='/dev/pts/1', baudrate=115200)

# --- Plot setup ---
fs = 200
n_channels = 4
win_size = 1000

win = pg.GraphicsLayoutWidget(show=True, title="EEG Stream")
win.show()

plots, curves, data = [], [], []

for i in range(n_channels):
    p = win.addPlot(row=i, col=0)
    p.setYRange(-2, 2)
    curve = p.plot(np.zeros(win_size), pen=pg.mkPen(color=(i*60, 200, 150)))
    plots.append(p)
    curves.append(curve)
    data.append(np.zeros(win_size))

def update():
    global data
    try:
        if ser.in_waiting:  # only read if data is available
            line = ser.readline().decode('utf-8').strip()
            print("Got line:", line)
            if line:
                values = [float(x) for x in line.split(',')]
                for i in range(n_channels):
                    data[i] = np.roll(data[i], -1)
                    data[i][-1] = values[i]
                    curves[i].setData(data[i])
    except Exception as e:
        print("Error:", e)
# --- Timer setup ---

timer = QtCore.QTimer()
timer.timeout.connect(update)
timer.start(5)

# --- Start event loop ---
QtWidgets.QApplication.instance().exec_()