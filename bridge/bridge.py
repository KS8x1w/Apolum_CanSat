import serial
import requests
import time
import signal
import sys
import glob
import hmac
import hashlib
import os

from dotenv import load_dotenv

load_dotenv()

# -----------------------
API_URL = os.getenv("NGROK_URL") + "/insert"

API_KEY = os.getenv("API_KEY")

SECRET = os.getenv("HMAC_SECRET").encode()

BAUDRATE = 115200

ser = None

# -----------------------
def handler(sig, frame):

    global ser

    print("\n[!] EXIT SAFE")

    try:
        if ser:
            ser.close()
    except:
        pass

    sys.exit(0)

signal.signal(signal.SIGINT, handler)

# -----------------------
def find_rx():

    ports = glob.glob("/dev/ttyUSB*") + \
            glob.glob("/dev/ttyACM*")

    for p in ports:

        try:

            s = serial.Serial(
                p,
                BAUDRATE,
                timeout=1
            )

            s.close()

            return p

        except:
            continue

    return None

# -----------------------
def open_serial():

    while True:

        port = find_rx()

        if not port:
            print("[-] WAIT RX...")
            time.sleep(2)
            continue

        try:

            print("[i] OPEN SERIAL...")

            s = serial.Serial(
                port,
                BAUDRATE,
                timeout=2
            )

            s.reset_input_buffer()

            print("[+] SERIAL OK")

            return s

        except Exception as e:

            print("[-] WAIT USB:", e)

            time.sleep(2)

# -----------------------
def verify(payload, mac):

    calc = hmac.new(
        SECRET,
        payload.encode(),
        hashlib.sha256
    ).hexdigest()

    return hmac.compare_digest(
        calc,
        mac.lower()
    )

# -----------------------
def parse(line):

    try:

        parts = line.strip().split(",")

        if len(parts) < 5:
            return None

        base = ",".join(parts[0:4])

        mac = parts[4]

        if not verify(base, mac):

            print("HMAC FAIL")

            return None

        return {
            "altitud": float(parts[1]),
            "temperatura": float(parts[2]),
            "presion": float(parts[3])
        }

    except:
        return None

# -----------------------
def main():

    global ser

    print("[+] BRIDGE HMAC START")

    ser = open_serial()

    while True:

        try:

            line = ser.readline() \
                .decode(errors="ignore") \
                .strip()

            if not line:
                continue

            print("RAW:", line)

            data = parse(line)

            if data:

                try:

                    r = requests.post(
                        API_URL,
                        json=data,
                        headers={
                            "x-api-key": API_KEY
                        },
                        timeout=2
                    )

                    print("➡️ SENT:", data)

                    print(
                        "⬅️ API:",
                        r.status_code
                    )

                except Exception as e:

                    print("[!] API ERROR:", e)

        except Exception as e:

            print("[!] SERIAL ERROR:", e)

            try:
                ser.close()
            except:
                pass

            time.sleep(2)

            ser = open_serial()

# -----------------------
if __name__ == "__main__":
    main()
