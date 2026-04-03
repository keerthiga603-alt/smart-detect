import serial
import time

# 🔹 Replace COM5 with your actual COM port
gsm = serial.Serial('COM5', baudrate=9600, timeout=5)
time.sleep(2)

# 🔹 Send SMS
print("📡 Connecting to GSM Module...")
gsm.write(b'AT\r')
time.sleep(1)
print(gsm.readlines())

gsm.write(b'AT+CMGF=1\r')  # Set SMS text mode
time.sleep(1)
gsm.write(b'AT+CMGS="+91XXXXXXXXXX"\r')  # Replace with your mobile number
time.sleep(1)
gsm.write("Alert! Missing person detected near camera zone.\r".encode())
gsm.write(bytes([26]))  # Ctrl+Z to send SMS
print("✅ SMS Sent Successfully!")
gsm.close()
