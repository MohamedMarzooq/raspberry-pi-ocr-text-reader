import cv2
import pytesseract


def main():
    # Ensure Tesseract is installed and available on your system PATH.
    camera = cv2.VideoCapture(0)

    if not camera.isOpened():
        raise RuntimeError("Could not open camera. Check camera connection and permissions.")

    print("Press 'r' to read text from the current frame.")
    print("Press 'q' to quit.")

    try:
        while True:
            ret, frame = camera.read()
            if not ret:
                print("Could not read a frame from the camera.")
                break

            cv2.imshow("Camera OCR", frame)
            key = cv2.waitKey(1) & 0xFF

            if key == ord("r"):
                gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
                thresh = cv2.threshold(
                    gray, 150, 255, cv2.THRESH_BINARY
                )[1]
                detected_text = pytesseract.image_to_string(thresh)

                print("\nDetected text:")
                print("----------------")
                print(detected_text.strip() or "No text detected.")
                print("----------------")

            if key == ord("q"):
                break
    finally:
        camera.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
