import time, math, random

writer_port = "/dev/pts/2"

# Open the writer end of the pseudo-terminal
with open(writer_port, "w") as f:
    t = 0.0
    fs = 200  # sample rate in Hz
    while True:
        # Generate four mock EEG-like channels
        ch1 = math.sin(2*math.pi*10*t) + random.uniform(-0.05, 0.05)
        ch2 = math.sin(2*math.pi*6*t) + random.uniform(-0.05, 0.05)
        ch3 = math.sin(2*math.pi*20*t) + random.uniform(-0.05, 0.05)
        ch4 = math.sin(2*math.pi*1*t) + random.uniform(-0.05, 0.05)

        # Write one line of comma-separated values with newline
        f.write(f"{ch1:.3f},{ch2:.3f},{ch3:.3f},{ch4:.3f}\n")
        f.flush()

        # Advance time and sleep to simulate fs=200 Hz
        t += 1/fs
        time.sleep(1/fs)
