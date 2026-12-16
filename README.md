# Raspberry Pi OCR Text Reader

An embedded-systems project exploring how printed text can be captured with a camera, converted into machine-readable text using Optical Character Recognition (OCR), and presented through speech output.

## Project overview

The project combines:
- **Image capture:** OpenCV camera input.
- **OCR:** Tesseract or EasyOCR extracts text from captured frames.
- **Speech output:** Python text-to-speech support using `pyttsx3`; the accompanying academic implementation also describes lightweight eSpeak speech output on Raspberry Pi.
- **Embedded platform:** Raspberry Pi deployment is the intended target described in the project work.

The supplied Python scripts are development prototypes. The Tesseract camera example was originally configured on Windows; the scripts here avoid a hard-coded Windows executable path. Check that the required OCR engine is installed and available on your system before running them.

## Repository structure

```
.
├── src/
│   ├── camera_ocr_tesseract.py
│   ├── ocr_speech_easyocr.py
│   └── text_to_speech.py
├── requirements.txt
└── README.md
```

## Requirements

- Python 3.9+
- A webcam or supported camera
- OpenCV
- Tesseract OCR (for `camera_ocr_tesseract.py`) **or** EasyOCR (for `ocr_speech_easyocr.py`)
- A working audio output device (for speech scripts)

Install Python packages:

```bash
python -m pip install -r requirements.txt
```

Install the Tesseract OCR system package separately and ensure its executable is on your PATH. On Raspberry Pi OS, install it with the system package manager:

```bash
sudo apt update
sudo apt install tesseract-ocr
```

## Run

### Camera OCR with Tesseract

```bash
python src/camera_ocr_tesseract.py
```

Press **r** to extract text from the current camera frame and **q** to quit.

### Camera OCR with EasyOCR and speech

```bash
python src/ocr_speech_easyocr.py
```

Press **r** to scan the current frame and read detected text aloud. Press **q** to quit.

### Text-to-speech test

```bash
python src/text_to_speech.py
```

Enter text to hear it spoken. Type `exit` to stop.

## Raspberry Pi deployment notes

1. Use Raspberry Pi OS and connect a compatible USB camera or camera module.
2. Install Python dependencies and the relevant OCR engine.
3. Connect a speaker or audio output device.
4. Test camera access and audio output independently before running the complete workflow.
5. For a lightweight offline speech engine, eSpeak can be installed and invoked from the Raspberry Pi environment.

Camera permissions, audio configuration, and package availability can vary by Raspberry Pi OS release and hardware.

## Current scope and future improvements

- Improve image preprocessing for uneven lighting and angled text.
- Add confidence filtering and clearer handling of empty OCR results.
- Add language selection and multilingual OCR.
- Benchmark recognition latency and CPU/memory usage on Raspberry Pi hardware.
- Package the application with a simple user interface.

## Project context

This repository organizes the Python OCR and speech prototypes associated with the project. The accompanying academic work discusses a Raspberry Pi-based text-to-speech implementation and OCR-based text extraction. Performance figures should be treated as results reported in that project document, not as independently reproduced benchmarks from this repository.

## Author

**H. M. Mohamed Marzooq**  
Electronics and Communication Engineering  
Sathyabama Institute of Science and Technology
