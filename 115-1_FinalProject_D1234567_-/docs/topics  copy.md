| Topic | 方向 | Payload 範例 | QoS | Retain | 說明 |
| :--- | :--- | :--- | :---: | :---: | :--- |
| `D1546822/aita/esp32/dht22` | ESP32 → Broker | `{"temp": 25.4, "hum": 62.0}` | 0 / 1 | 否 | 每 10 秒上報溫濕度 JSON 資料 |
| `D1546822/aita/esp32/cmd` | Dashboard → ESP32 | `buzzer_on` | 1 | 是 | 遠端控制指令（若擴充訂閱功能可納入） |
