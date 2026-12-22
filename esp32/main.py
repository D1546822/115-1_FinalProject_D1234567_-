import network, time, json, dht, machine, ubinascii
from machine import Pin,PWM
from umqtt.simple import MQTTClient

STUDENT_ID = "D1546822"
WIFI_SSID = "FNHI2019-28 的 iPhone"
WIFI_PASS = "0928593511"
MQTT_BROKER = "mqtt.clearsky.idv.tw"
MQTT_PORT = 1883
MQTT_USER = "aita"
MQTT_PASS = "AITAb109"
CLIENT_ID = STUDENT_ID.encode()
TOPIC = (STUDENT_ID + "/aita/esp32/dht22").encode()

DHT_PIN = 4
INTERVAL = 10
r = Pin(23, Pin.OUT)
g = Pin(22, Pin.OUT)
b = Pin(21, Pin.OUT)

#CLIENT_ID = b"esp32-" + ubinascii.hexlify(machine.unique_id())
sensor = dht.DHT11(Pin(DHT_PIN))

def wifi_connect():
    wlan = network. WLAN(network. STA_IF)
    wlan.active(True)
    if not wlan.isconnected():
        wlan. connect (WIFI_SSID, WIFI_PASS)
        for _ in range(20):
            if wlan.isconnected():
                break
            time.sleep(1)
    if not wlan.isconnected():
        raise RuntimeError("Wi-Fi connect failed")
    print("Wi-Fi IP:", wlan.ifconfig() [0])

def mqtt_connect():
    c = MQTTClient(CLIENT_ID, MQTT_BROKER, port=MQTT_PORT,user=MQTT_USER, password=MQTT_PASS, keepalive=60)
    c.connect()
    print("MQTT connected:", MQTT_BROKER)
    return c

def main():
    wifi_connect()
    client = mqtt_connect()
    while True:
        try:
            sensor.measure()
            t = sensor.temperature()
            h = sensor.humidity()
        except OSError as e:
            print("DHT11 read error:", e)
            time.sleep(2)
            continue
        if h>=60:
            for i in range(5):
                g.value(0)
                b.value(0)
                r.value(1)
                time.sleep(0.1)
                b.value(0)
                r.value(0)
                g.value(0)
                time.sleep(0.1)
                g.value(0)
                r.value(1)
                b.value(0)
                time.sleep(0.1)
            buzzer = PWM(Pin(25))
            buzzer.freq(1000)
            buzzer.duty(1)
            time.sleep(0.5)
            buzzer.duty(0)
        elif h>=55:
            g.value(0)
            b.value(0)
            r.value(1)
        elif h>=50:
            g.value(1)
            b.value(0)
            r.value(1)
        else:
            g.value(0)
            b.value(0)
            r.value(0)
        payload = json.dumps({"temp": t, "hum": h})
        try:
            client.publish(TOPIC, payload)
            print("Published:", payload)
        except OSError as e:
            print("MQTT error, reconnecting:", e)
            try:
                client.disconnect()
            except Exception:
                pass
            time.sleep(5)
            try:
                wifi_connect()
                client = mqtt_connect()
            except Exception as e2:
                print("Reconnect failed:", e2)
        time.sleep(INTERVAL)
if __name__ == "__main__":
    main()