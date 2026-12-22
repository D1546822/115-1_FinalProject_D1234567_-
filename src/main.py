
import tkinter as tk
import json
import paho.mqtt.client as mqtt

# MQTT 設定
STUDENT_ID = "D1546822"
MQTT_BROKER = "mqtt.clearsky.idv.tw"
MQTT_PORT = 1883
MQTT_USER = "aita"
MQTT_PASS = "AITAb109"

TOPIC = STUDENT_ID + "/aita/esp32/dht22"

# 接收 MQTT 資料
def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("MQTT 連線成功")
        client.subscribe(TOPIC)
    else:
        print("MQTT 連線失敗:", rc)

def on_message(client, userdata, msg):
    try:
        data = json.loads(msg.payload.decode())

        temp = data["temp"]
        hum = data["hum"]

        # 更新電腦畫面
        root.after(0, update_display, temp, hum)

    except Exception as e:
        print("資料錯誤:", e)

# 更新顯示
def update_display(temp, hum):
    temp_label.config(text=f"{temp} °C")
    hum_label.config(text=f"{hum} %")

    if hum >= 60:
        status_label.config(
            text="濕度過高！警告",
            fg="red"
        )
    elif hum >= 55:
        status_label.config(
            text="濕度偏高",
            fg="orange"
        )
    elif hum >= 50:
        status_label.config(
            text="濕度正常偏高",
            fg="blue"
        )
    else:
        status_label.config(
            text="環境正常",
            fg="green"
        )

# 建立電腦視窗
root = tk.Tk()
root.title("ESP32 溫濕度監控系統")
root.geometry("500x400")
root.configure(bg="#202b3c")

title = tk.Label(
    root,
    text="ESP32 環境監控系統",
    font=("Arial", 22, "bold"),
    fg="white",
    bg="#202b3c"
)
title.pack(pady=25)

temp_label = tk.Label(
    root,
    text="-- °C",
    font=("Arial", 30),
    fg="#ffcc66",
    bg="#202b3c"
)
temp_label.pack(pady=15)

tk.Label(
    root,
    text="目前溫度",
    font=("Arial", 14),
    fg="white",
    bg="#202b3c"
).pack()

hum_label = tk.Label(
    root,
    text="-- %",
    font=("Arial", 30),
    fg="#66ccff",
    bg="#202b3c"
)
hum_label.pack(pady=15)

tk.Label(
    root,
    text="目前濕度",
    font=("Arial", 14),
    fg="white",
    bg="#202b3c"
).pack()

status_label = tk.Label(
    root,
    text="等待資料...",
    font=("Arial", 18, "bold"),
    fg="white",
    bg="#202b3c"
)
status_label.pack(pady=25)

# MQTT 連線
client = mqtt.Client()
client.username_pw_set(MQTT_USER, MQTT_PASS)
client.on_connect = on_connect
client.on_message = on_message

client.connect(MQTT_BROKER, MQTT_PORT, 60)
client.loop_start()

root.mainloop()

client.loop_stop()
client.disconnect()
