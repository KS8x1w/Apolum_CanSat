# 🛰️ CanSat Apolum — Telemetry & IoT System

## 👨‍🚀 Apolum Team

The **CanSat Apolum project** is developed by Team Apolum from IES Portada Alta (Málaga, Spain).

📸 Team Instagram: https://www.instagram.com/apolum_25/

This project is part of the **CanSat educational programme**, an initiative promoted by the **European Space Agency (ESA)** and coordinated in Spain by **ESERO Spain**.

---

## 🚀 What is a CanSat?

A **CanSat** is an educational project created by the European Space Agency (ESA) where students design and build a miniature satellite inside the volume of a soda can.

The mission simulates a real space mission, including:

- telemetry acquisition
- wireless communication
- environmental sensing
- real-time data analysis
- descent or transmission systems

---

## 🧠 System Architecture

```
TX (ESP32 + BMP280 + LoRa)
        ↓
RX (ESP32 receiver)
        ↓ USB Serial
Python Bridge
        ↓ REST API
FastAPI Backend
        ↓
MariaDB Database
        ↓
Google Colab Dashboard
```

---

## 🧩 Hardware

### 📡 TX (Transmitter)
- ESP32 LILYGO T-Beam
- BMP280 sensor (temperature, pressure, altitude)
- 868MHz LoRa module
- Battery powered

### 📡 RX (Receiver)
- ESP32 LILYGO T-Beam
- 868MHz LoRa module
- USB connection to PC

---

## 🌡️ BMP280 Sensor

Measures:

- Temperature (°C)
- Pressure (hPa)
- Altitude (m)

---

## ⚙️ Installation

### 1. Clone repository

```bash
git clone https://github.com/KS8x1w/Apolum_CanSat
cd Proyecto-GitHub
```

---

### 2. Setup environment

```bash
cp .env.example .env
```

Edit `.env`:

```env
API_KEY=CHANGE_ME
DB_PASSWORD=CHANGE_ME
HMAC_SECRET=CHANGE_ME
NGROK_TOKEN=CHANGE_ME
NGROK_URL=https://your-url.ngrok-free.app
```

---

### 3. Start system

```bash
docker compose up -d --build
```

---

### 4. Run bridge

```bash
cd bridge
pip install -r requirements.txt
python bridge.py
```

---

### 5. Flash firmware

TX:
```bash
arduino-cli upload -p <TX_PORT> --fqbn esp32:esp32:esp32 tx/
```

RX:
```bash
arduino-cli upload -p <RX_PORT> --fqbn esp32:esp32:esp32 rx/
```

---

## 📡 REST API

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /insert | Insert telemetry |
| GET | /datos | Get telemetry |
| POST | /reset | Reset database |

---

## 🔐 Security

- API Key authentication (`x-api-key`)
- HMAC SHA256 packet integrity
- Docker isolated backend
- Bridge validation layer

---

## 📊 Google Colab Dashboard

Real-time visualization of:

- temperature
- pressure
- altitude

Features:
- live plotting
- automatic refresh
- database reset button

---

## ⚠️ Warnings

> [!WARNING]
> Remember to set all the environment variables in the .env file.

> [!WARNING]
> Remember that in GoogleColab you have to hardcode the API-KEY on the code.

> [!WARNING]
> This is an educational project under the ESA / ESERO CanSat programme.

---

## 👨‍🚀 Team

**Apolum Team**  
📍 IES Portada Alta — Málaga, Spain  

📸 Instagram: https://instagram.com/apolum_25

--- 

# 👨‍💻 Apolum's developer

> **Kristian Svetoslavov Sekulov - </KS8>**

📸 **Instagram**: https://www.instagram.com/_kristian.sekulov_/
