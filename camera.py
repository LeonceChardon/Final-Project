import cv2
from preprocess import process
import time

def camera():
    webcam = cv2.VideoCapture(0)
    webcam.set(3, 320)
    webcam.set(4, 240)
    while True:
        success, frame = webcam.read()
        if success == False:
            break
        start_time = time.perf_counter()
        processed_frame = process(frame)
        end_time = time.perf_counter()
        processing_time = end_time - start_time
        fps = 1 / processing_time
        cv2.putText(processed_frame, f"FPS: {fps:.1f}", (10, 25),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
        cv2.imshow("Camera", processed_frame)
        if cv2.waitKey(1) == ord("q"):
            break
    webcam.release()
    cv2.destroyAllWindows()