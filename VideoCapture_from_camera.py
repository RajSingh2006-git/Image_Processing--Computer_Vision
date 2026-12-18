
import cv2

# Open default MacBook camera
cap = cv2.VideoCapture(0)

print("Camera opened:", cap.isOpened())

if not cap.isOpened():
    print("Camera not opening. Check camera permission.")
else:

    while True:

        ret, frame = cap.read()

        if not ret:
            print("Unable to read camera frame")
            break

        # Convert into grayscale
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        # Display frames
        cv2.imshow("Color Frame", frame)
        cv2.imshow("Gray Frame", gray)

        # Press q to exit
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

# Release camera after loop
cap.release()
cv2.destroyAllWindows()
