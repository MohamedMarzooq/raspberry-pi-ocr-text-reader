import cv2
import easyocr
import pyttsx3


def main():
    reader = easyocr.Reader(["en"])
    speech = pyttsx3.init()
    speech.setProperty("rate", 160)

    camera = cv2.VideoCapture(0)
    if not camera.isOpened():
        raise RuntimeError("Could not open camera. Check camera connection and permissions.")

    print("Press 'r' to scan text and read it aloud.")
    print("Press 'q' to quit.")

    try:
        while True:
            ret, frame = camera.read()
            if not ret:
                print("Could not read a frame from the camera.")
                break

            cv2.imshow("Camera", frame)
            key = cv2.waitKey(1) & 0xFF

            if key == ord("r"):
                results = reader.readtext(frame)
                spoken_text = " ".join(text for _, text, confidence in results if confidence >= 0.35)

                for bbox, text, confidence in results:
                    top_left = tuple(map(int, bbox[0]))
                    bottom_right = tuple(map(int, bbox[2]))
                    cv2.rectangle(frame, top_left, bottom_right, (0, 255, 0), 2)
                    cv2.putText(
                        frame,
                        text,
                        (top_left[0], max(20, top_left[1] - 10)),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.6,
                        (0, 255, 0),
                        2,
                    )

                cv2.imshow("Detected Text", frame)

                if spoken_text.strip():
                    print("Detected:", spoken_text)
                    speech.say(spoken_text)
                    speech.runAndWait()
                else:
                    print("No readable text detected.")

            if key == ord("q"):
                break
    finally:
        camera.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
