# AI-Based Semiconductor Wafer Defect Detection & Analysis

## Overview
An automated optical inspection (AOI) workflow designed to classify semiconductor wafer surface defects, score defect severity, and evaluate overall manufacturing quality and process survivability.

## Tech Stack & Tools
- **Language:** Python
- **Computer Vision:** OpenCV (image preprocessing & enhancement)
- **Object Detection:** YOLO (defect localization & classification)
- **Hardware Concept:** Camera acquisition setup with microcontroller-controlled conveyor handling

## Methodology & Workflow
1. **Image Acquisition:** Camera captures high-resolution images of wafer surfaces moving along a conveyor.
2. **Preprocessing:** OpenCV applies noise reduction, contrast enhancement, and thresholding to prepare images for detection.
3. **Defect Detection:** A YOLO-based detection model locates and classifies surface anomalies (e.g., scratches, particles, pattern defects).
4. **Root Cause Analysis:** Detected defects are mapped against a knowledge base to identify likely manufacturing root causes.
5. **Quality Assessment & Decision:** Calculates a defect severity score and remaining process survivability to output recommendations (accept, rework, re-inspect, or reject).

## Future Scope
- Integrate real-time camera feed inference using edge AI hardware.
- Expand dataset variety for rarer wafer defect classes.
- Add an automated reporting dashboard for yield tracking.
