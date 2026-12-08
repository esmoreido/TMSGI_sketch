import paho.mqtt.client as mqtt
import time
import random
import math
from datetime import datetime

# --- Настройки подключения (подставьте свои) ---
BROKER = "localhost"
PORT = 1883
USERNAME = "student"
PASSWORD = "sixseven"
TOPIC = "test-topic"

# --- Настройки "датчика" ---
INTERVAL = 5                  # секунд между отправками
BASE_TEMP = 22.5              # базовая комнатная температура
AMPLITUDE = 1.5               # амплитуда "колебаний" (имитация дня/ночи)
NOISE = 0.3                   # случайный шум

def on_connect(client, userdata, flags, reason_code, properties):
    if reason_code == 0:
        print(f"✅ Подключено к {BROKER}:{PORT}")
    else:
        print(f"❌ Ошибка подключения: {reason_code}")

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.username_pw_set(USERNAME, PASSWORD)
client.on_connect = on_connect
client.connect(BROKER, PORT, keepalive=60)
client.loop_start()
time.sleep(1)

print(f"🌡️  Датчик запущен. Топик: {TOPIC}, интервал: {INTERVAL} сек.")
print("   Ctrl+C для остановки.\n")

start_time = time.time()

try:
    while True:
        elapsed = time.time() - start_time

        # Плавное изменение температуры по синусоиде + случайный шум
        # (имитирует нагрев/остывание комнаты в течение времени)
        smooth = BASE_TEMP + AMPLITUDE * math.sin(elapsed / 60.0)
        temperature = round(smooth + random.uniform(-NOISE, NOISE), 2)

        # Влажность тоже меняется плавно, но в противофазе
        humidity = round(50.0 - 5.0 * math.sin(elapsed / 60.0) + random.uniform(-2, 2), 1)

        # Формат Influx Line Protocol — Telegraf поймёт без настроек
        payload = f"mqtt_consumer,location=room temperature={temperature},humidity={humidity}"

        result = client.publish(TOPIC, payload, qos=1)

        if result.rc == mqtt.MQTT_ERR_SUCCESS:
            print(f"📤 [{datetime.now().strftime('%H:%M:%S')}] "
                  f"T={temperature}°C, H={humidity}%")
        else:
            print(f"❌ Ошибка отправки: {result.rc}")

        time.sleep(INTERVAL)

except KeyboardInterrupt:
    print("\n🛑 Остановка...")
finally:
    client.loop_stop()
    client.disconnect()
    print("🔌 Отключено")
