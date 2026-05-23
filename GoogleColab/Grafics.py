# @title
import time
import requests
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from IPython.display import clear_output, display

url = "https://your-ngrok-url.ngrok-free.app" + "/datos"
headers = {"x-api-key": "YOUR_API_KEY"}

def get_data():
    try:
        r = requests.get(url, headers=headers, timeout=5)

        if r.status_code != 200:
            print("[!] Error API:", r.status_code)
            return pd.DataFrame()

        data = r.json()

        if isinstance(data, dict) and "data" in data:
            data = data["data"]

        df = pd.DataFrame(data)

        if df.empty:
            return df

        df["fecha"] = pd.to_datetime(df["fecha"], errors="coerce")
        return df.sort_values("fecha")

    except Exception as e:
        print("[!] Error conexión:", e)
        return pd.DataFrame()


def draw_dashboard(df):

    last = df.iloc[-1]

    clear_output(wait=True)

    # =========================
    # HEADER ESTILO PANEL
    # =========================
    print("🛰 CAN-SAT LIVE DASHBOARD")
    print("=" * 40)

    print(f"🌡 Temperatura: {last['temperatura']:.2f} °C")
    print(f"🏔 Altitud: {last['altitud']:.2f} m")
    print(f"🌪 Presión: {last['presion']:.2f} hPa")

    print("=" * 40)

    fig, axs = plt.subplots(3, 1, figsize=(12, 10), sharex=True)

    # ---- TEMPERATURA
    axs[0].plot(df["fecha"], df["temperatura"], color="red", linewidth=2)
    axs[0].set_title("Temperatura (°C)")
    axs[0].grid(alpha=0.3)

    # ---- ALTITUD
    axs[1].plot(df["fecha"], df["altitud"], color="blue", linewidth=2)
    axs[1].set_title("Altitud (m)")
    axs[1].grid(alpha=0.3)

    # ---- PRESIÓN
    axs[2].plot(df["fecha"], df["presion"], color="green", linewidth=2)
    axs[2].set_title("Presión (hPa)")
    axs[2].grid(alpha=0.3)

    # FORMATO TIEMPO
    axs[2].xaxis.set_major_formatter(mdates.DateFormatter('%H:%M:%S'))

    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()


# =========================
# LOOP LIVE
# =========================
while True:

    df = get_data()

    if df.empty:
        clear_output(wait=True)
        print("[!] Sin datos en API...")
        time.sleep(5)
        continue

    draw_dashboard(df)

    time.sleep(3)
