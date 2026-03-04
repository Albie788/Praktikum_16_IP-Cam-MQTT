import cv2
import mediapipe as mp
import paho.mqtt.client as mqtt

mqttbroker = "mqtt-dashboard.com"
topic = "tangan"

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.connect(mqttbroker)
client.loop_start()

cap = cv2.VideoCapture("https:172.16.237.92:8080/video")

if not cap.isOpened():
    print("kamera tidak terbuka")
    exit()

mp_hands = mp.solutions.hands
hands = mp_hands.Hands()
while True:
    success, img = cap.read()
    imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(imgRGB)
    if results.multi_hand_landmarks:
        client.publish(topic, "ada tangan")
        print ("ada tangan")
    else :
        client.publish(topic, "tidak ada tangan")
        print("tidak ada tangan")
    cv2.waitKey(1)
    cv2.imshow("Deteksi", img)
    
cap.release()
cv2.destroyAllWindows()
client.loop_stop()
client.disconnect()