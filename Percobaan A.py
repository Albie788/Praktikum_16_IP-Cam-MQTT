import cv2
cap = cv2.VideoCapture("https:172.16.237.92:8080/video")
while True:
    ret , frame = cap.read()
    cv2.imshow('IP Cam', frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
cap.release()
cv2.destroyAllWindows()