import serial
from openpyxl import Workbook

ser = serial.Serial('COM5', 115200, timeout=1)

wb = Workbook()
ws = wb.active

ws.append(["time", "temp", "humidity", "bpm", "spo2", "ax", "ay", "az"])

print("Recording started...")

while True:
    try:
        # READ RAW BYTES (NO CRASH POSSIBLE)
        line = ser.readline()

        # SAFE decode (THIS is the key fix)
        line = line.decode("utf-8", errors="ignore").strip()

        if not line:
            continue

        # skip ESP garbage / boot text
        if "START" in line or len(line) < 10:
            continue

        data = line.split(",")

        if len(data) == 8:
            ws.append(data)
            print("Saved:", data)

    except KeyboardInterrupt:
        print("\nSaving Excel file...")
        wb.save("sensor_data.xlsx")
        print("Saved ✔ sensor_data.xlsx")
        break

ser.close()