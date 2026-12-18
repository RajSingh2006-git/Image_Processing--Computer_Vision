
import cv2
import os

# Create folder on Desktop
folder_path = os.path.expanduser("~/Desktop/frames")

os.makedirs(folder_path, exist_ok=True)

print("Folder created at:", folder_path)
print("Folder exists:", os.path.exists(folder_path))

vidcap = cv2.VideoCapture(0)

count = 0

while True:

    ret, image = vidcap.read()

    if not ret:
        break

    image_path = os.path.join(
        folder_path, f"imgN{count}.jpg"
    )

    cv2.imwrite(image_path, image)

    cv2.imshow("Video", image)
    print(count)

    count += 1

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

vidcap.release()
cv2.destroyAllWindows()
