import cv2
import numpy as np


def preprocess_wafer_image(image_path: str) -> np.ndarray:
    """Load and preprocess a semiconductor wafer image using OpenCV."""
    image = cv2.imread(image_path)
    if image is None:
        raise FileNotFoundError(f"Could not load image: {image_path}")

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    denoised = cv2.GaussianBlur(gray, (5, 5), 0)
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    enhanced = clahe.apply(denoised)
    return enhanced


def assess_quality(defects: list[dict]) -> dict:
    """Score defect severity and recommend a manufacturing action."""
    if not defects:
        return {"severity_score": 0, "decision": "ACCEPT"}

    severity_score = sum(d.get("confidence", 0.5) * 10 for d in defects)
    if severity_score < 15:
        decision = "RE-INSPECT"
    elif severity_score < 30:
        decision = "REWORK"
    else:
        decision = "REJECT"

    return {
        "severity_score": round(severity_score, 2),
        "defect_count": len(defects),
        "decision": decision,
    }


if __name__ == "__main__":
    print("Semiconductor Wafer Defect Detection & Quality Assessment Pipeline")
    sample_defects = [{"class": "scratch", "confidence": 0.85}]
    result = assess_quality(sample_defects)
    print("Sample Assessment:", result)
