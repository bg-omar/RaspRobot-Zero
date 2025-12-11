import serial

ser = serial.Serial("/dev/ttyACM0", 115200, timeout=0.1)

def send_drive(v_lin, v_ang):
    cmd = f"DRIVE {v_lin:.3f} {v_ang:.3f}\n"
    ser.write(cmd.encode("ascii"))

def read_feedback():
    line = ser.readline().decode(errors="ignore").strip()
    # parse if not empty
    return line

