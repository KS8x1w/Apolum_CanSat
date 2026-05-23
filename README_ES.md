# 🛰️ CanSat Apolum — Sistema de Telemetría e IoT

## 👨‍🚀 Equipo Apolum

El proyecto **CanSat Apolum** ha sido desarrollado por el equipo Apolum del IES Portada Alta (Málaga, España).

📸 Instagram del equipo: https://www.instagram.com/apolum_25/

Este proyecto se realiza como simulación educativa de misión espacial dentro del programa **CanSat**, promovido por la **ESA (European Space Agency)** y coordinado en España por **ESERO Spain**.

---

## 🚀 ¿Qué es un CanSat?

Un **CanSat** es una iniciativa educativa de la Agencia Espacial Europea (ESA) en la que los estudiantes diseñan, construyen y lanzan un satélite en miniatura del tamaño de una lata de refresco.

El objetivo es simular una misión espacial real, incluyendo:

- adquisición de telemetría
- comunicación inalámbrica
- sensado ambiental
- análisis de datos en tiempo real
- sistemas de recuperación o transmisión en descenso

---

## 🧠 Arquitectura del sistema

```
TX (ESP32 + BMP280 + LoRa)
        ↓
RX (ESP32 receptor)
        ↓ USB Serial
Bridge Python
        ↓ API REST
FastAPI Backend
        ↓
MariaDB
        ↓
Google Colab Dashboard
```

---

## 🧩 Hardware utilizado

### 📡 TX (Transmisor)
- ESP32 LILYGO T-Beam
- Sensor BMP280 (temperatura, presión, altitud)
- Módulo LoRa 868MHz
- Alimentación por batería

### 📡 RX (Receptor)
- ESP32 LILYGO T-Beam
- Módulo LoRa 868MHz
- Conexión USB al ordenador

---

## 🌡️ Sensor BMP280

Mide:

- Temperatura (°C)
- Presión atmosférica (hPa)
- Altitud (m calculada)

---

## ⚙️ Instalación

### 1. Clonar repositorio

```bash
git clone https://github.com/KS8x1w/Apolum_CanSat
cd Proyecto-GitHub
```

---

### 2. Configurar entorno

```bash
cp .env.example .env
```

Editar:

```env
API_KEY=CHANGE_ME
DB_PASSWORD=CHANGE_ME
HMAC_SECRET=CHANGE_ME
NGROK_TOKEN=CHANGE_ME
NGROK_URL=https://your-url.ngrok-free.app
```

---

### 3. Levantar sistema

```bash
docker compose up -d --build
```

---

### 4. Ejecutar bridge

```bash
cd bridge
pip install -r requirements.txt
python bridge.py
```

---

### 5. Cargar firmware

TX:
```bash
arduino-cli upload -p <PUERTO_TX> --fqbn esp32:esp32:esp32 tx/
```

RX:
```bash
arduino-cli upload -p <PUERTO_RX> --fqbn esp32:esp32:esp32 rx/
```

---

## 📡 API REST

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| POST | /insert | Inserta telemetría |
| GET | /datos | Obtiene datos |
| POST | /reset | Reinicia base de datos |

---

## 🔐 Seguridad

- API Key (`x-api-key`)
- Integridad de paquetes con HMAC SHA256
- Backend aislado con Docker
- Validación de datos en el bridge

---

## 📊 Dashboard en Google Colab

Visualización en tiempo real de:

- temperatura
- presión
- altitud

Incluye:
- gráficos dinámicos
- actualización automática
- botón de reinicio de base de datos

---

## ⚠️ Advertencias

> [!WARNING]
> Recuerda poner todas las variables en el .env.

> [!WARNING]
> Recuerda que en GoogleColab tienes que poner manualmente en el código la API-KEY.

> [!WARNING]
> Proyecto con fines educativos dentro del programa CanSat de la ESA/ESERO.

---

## 👨‍🚀 Equipo

**Equipo Apolum**  
📍 IES Portada Alta — Málaga, España  

📸 Instagram: https://www.instagram.com/apolum_25/

---

## 👨‍💻 Desarrollador de Apolum

> **Kristian Svetoslavov Sekulov - </KS8>**

📸 **Instagram**: https://www.instagram.com/_kristian.sekulov_/
