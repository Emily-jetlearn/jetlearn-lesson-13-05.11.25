import cv2

def rescaleFrame(frame, scale=0.50):
    width = int(frame.shape[1]*scale)
    height = int(frame.shape[1]*scale)
    dimensions = (width,height)

    return cv2.resize(frame, dimensions)

capture  = cv2.VideoCapture(r"C:\Users\olada\OneDrive\Desktop\Opencv\videos\dog.mp4")

while True:
    isTrue, frame = capture.read()
    frame_resized = rescaleFrame(frame, scale = 0.20)
    cv2.imshow("original video", frame)
    cv2.imshow("resized video", frame_resized)
    if cv2.waitKey(20) and 0XFF == ord("q"):
        break

capture.release()
cv2.destroyAllWindows()
