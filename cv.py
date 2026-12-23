import cv2

print("Version:", cv2.__version__)

print("Cascade:", hasattr(cv2, "CascadeClassifier"))

face = cv2.CascadeClassifier(
    cv2.data.haarcascades +
    "haarcascade_frontalface_default.xml"
)

print("Model loaded:", not face.empty())
