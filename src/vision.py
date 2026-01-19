from __future__ import annotations

import logging
from pathlib import Path
from typing import Iterable, List, Optional, Tuple

import numpy as np
from PIL import Image

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

try:
    import cv2
except ImportError:  # pragma: no cover - optional dependency
    cv2 = None

try:
    import torch
    from torchvision import models, transforms
    from torchvision.models.detection import (
        FasterRCNN_ResNet50_FPN_Weights,
        fasterrcnn_resnet50_fpn,
    )
except ImportError:  # pragma: no cover - optional dependency
    torch = None
    models = None
    transforms = None
    fasterrcnn_resnet50_fpn = None
    FasterRCNN_ResNet50_FPN_Weights = None


def load_breed_model(device: Optional[str] = None):
    """Load an ImageNet-pretrained ResNet50 for breed prediction."""
    if models is None:
        logger.warning("torchvision not available; breed model disabled.")
        return None
    weights = models.ResNet50_Weights.IMAGENET1K_V2
    model = models.resnet50(weights=weights)
    model.eval()
    preprocess = weights.transforms()
    categories = weights.meta.get("categories", [])
    device = device or ("cuda" if torch and torch.cuda.is_available() else "cpu")
    model.to(device)
    return model, preprocess, categories, device


def load_detection_model(device: Optional[str] = None):
    """Load a COCO-pretrained Faster R-CNN detector for cat/dog cropping."""
    if fasterrcnn_resnet50_fpn is None or FasterRCNN_ResNet50_FPN_Weights is None:
        logger.warning("torchvision detection not available; cropping disabled.")
        return None
    weights = FasterRCNN_ResNet50_FPN_Weights.DEFAULT
    model = fasterrcnn_resnet50_fpn(weights=weights)
    model.eval()
    preprocess = weights.transforms()
    categories = weights.meta.get("categories", [])
    device = device or ("cuda" if torch and torch.cuda.is_available() else "cpu")
    model.to(device)
    return model, preprocess, categories, device


def detect_animal_crop(
    image: Image.Image,
    detector_bundle,
    target_labels: Tuple[str, ...] = ("cat", "dog"),
    score_thresh: float = 0.6,
) -> Tuple[Image.Image, Optional[Tuple[int, int, int, int]], bool]:
    """Return cropped animal region if detected; otherwise the original image."""
    if detector_bundle is None or torch is None:
        return image, None, False

    model, preprocess, categories, device = detector_bundle
    tensor = preprocess(image).to(device)

    with torch.no_grad():
        outputs = model([tensor])[0]

    if "scores" not in outputs or "labels" not in outputs or "boxes" not in outputs:
        return image, None, False

    scores = outputs["scores"].detach().cpu().numpy()
    labels = outputs["labels"].detach().cpu().numpy()
    boxes = outputs["boxes"].detach().cpu().numpy()

    keep = []
    for idx, (score, label, box) in enumerate(zip(scores, labels, boxes)):
        if score < score_thresh:
            continue
        name = categories[label] if categories and label < len(categories) else ""
        if name.lower() in target_labels:
            keep.append((score, box))

    if not keep:
        return image, None, False

    # Choose highest-score detection
    keep.sort(key=lambda x: x[0], reverse=True)
    _, best_box = keep[0]
    x1, y1, x2, y2 = [int(v) for v in best_box]
    x1, y1 = max(x1, 0), max(y1, 0)
    x2, y2 = max(x2, x1 + 1), max(y2, y1 + 1)

    cropped = image.crop((x1, y1, x2, y2))
    return cropped, (x1, y1, x2, y2), True


def fallback_intensity_mask(image: Image.Image, center_clip: float = 0.1, quantile: float = 0.45) -> Optional[np.ndarray]:
    """Fallback foreground mask using darker regions near the center (useful when GrabCut fails)."""
    arr = np.array(image.convert("RGB"))
    if cv2 is not None:
        gray = cv2.cvtColor(arr, cv2.COLOR_RGB2GRAY)
    else:
        gray = np.dot(arr[..., :3], [0.2989, 0.5870, 0.1140])

    h, w = gray.shape
    y0 = int(h * center_clip)
    y1 = int(h * (1 - center_clip))
    x0 = int(w * center_clip)
    x1 = int(w * (1 - center_clip))

    gray_center = gray[y0:y1, x0:x1]
    thresh = np.quantile(gray_center, quantile)
    mask = (gray <= thresh).astype(np.uint8)

    # Keep only the center portion to avoid edges/background
    mask[:y0, :] = 0
    mask[y1:, :] = 0
    mask[:, :x0] = 0
    mask[:, x1:] = 0

    if cv2 is not None:
        kernel = np.ones((5, 5), np.uint8)
        mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)
        mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)

    if mask.sum() < 50:
        return None
    return mask


def predict_breed(
    image: Image.Image,
    model_bundle,
    topk: int = 3,
) -> List[Tuple[str, float]]:
    """Return top-k breed predictions from the pretrained model."""
    if model_bundle is None or torch is None:
        return []
    model, preprocess, classes, device = model_bundle
    tensor = preprocess(image).unsqueeze(0).to(device)
    with torch.no_grad():
        logits = model(tensor)
        probs = torch.softmax(logits, dim=1)[0]
        top_probs, top_idx = torch.topk(probs, k=topk)
    return [(classes[i], float(top_probs[j].item())) for j, i in enumerate(top_idx)]


def infer_animal_type_from_label(label: str) -> str:
    """Map ImageNet label to 'Cat' or 'Dog' when possible."""
    lower = label.lower()
    if any(word in lower for word in ["cat", "kitten", "siamese", "persian", "tabby"]):
        return "Cat"
    if any(word in lower for word in ["dog", "terrier", "retriever", "hound", "shepherd", "poodle"]):
        return "Dog"
    return "Dog"  # default


def grabcut_mask(image: Image.Image, bbox: Tuple[int, int, int, int]) -> Optional[np.ndarray]:
    """Use GrabCut to isolate the animal foreground within a bounding box (x,y,w,h)."""
    if cv2 is None:
        return None
    arr = np.array(image.convert("RGB"))
    mask = np.zeros(arr.shape[:2], np.uint8)
    x, y, w, h = bbox
    w = max(int(w), 1)
    h = max(int(h), 1)
    rect = (int(x), int(y), w, h)
    bgd_model = np.zeros((1, 65), np.float64)
    fgd_model = np.zeros((1, 65), np.float64)
    try:
        cv2.grabCut(arr, mask, rect, bgd_model, fgd_model, 5, cv2.GC_INIT_WITH_RECT)
        mask_out = np.where((mask == cv2.GC_FGD) | (mask == cv2.GC_PR_FGD), 1, 0).astype(np.uint8)
        if mask_out.sum() == 0:
            return None
        return mask_out
    except Exception:
        return None


def dominant_color_info(image: Image.Image, mask: Optional[np.ndarray] = None, k: int = 3) -> dict:
    """Estimate dominant color and black fraction via k-means."""
    arr = np.array(image.convert("RGB"))
    if mask is not None and mask.shape[:2] == arr.shape[:2]:
        flat = arr[mask.astype(bool)]
        if len(flat) == 0:
            flat = arr.reshape(-1, 3)
    else:
        flat = arr.reshape(-1, 3)
    if len(flat) > 50000:
        # sample to speed up clustering
        idx = np.random.choice(len(flat), size=50000, replace=False)
        flat = flat[idx]

    # Basic luminance/saturation stats for rule-based color decisions.
    luminance = flat.mean(axis=1)
    black_fraction = float((luminance < 45).mean())  # very dark pixels
    gray_fraction = 0.0
    mean_sat = None
    mean_val = None

    if cv2 is not None and len(flat) > 0:
        hsv = cv2.cvtColor(flat.reshape(-1, 1, 3).astype(np.uint8), cv2.COLOR_RGB2HSV).reshape(-1, 3)
        sat = hsv[:, 1] / 255.0
        val = hsv[:, 2] / 255.0
        mean_sat = sat.mean()
        mean_val = val.mean()
        gray_fraction = float(((sat < 0.25) & (val > 0.2) & (val < 0.85)).mean())

    if cv2 is None:
        dominant_rgb = flat.mean(axis=0)
    else:
        data = np.float32(flat)
        criteria = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 20, 1.0)
        _, labels, centers = cv2.kmeans(data, k, None, criteria, 5, cv2.KMEANS_RANDOM_CENTERS)
        counts = np.bincount(labels.flatten())
        dominant_rgb = centers[counts.argmax()]

    rgb = tuple(int(x) for x in dominant_rgb)
    channel_std = float(np.std(flat)) if len(flat) else 0.0

    # Decision rules:
    # 1) Mostly dark -> Black.
    # 2) Mostly neutral/low saturation -> Gray.
    # 3) Otherwise derive name from hue mapping.
    if black_fraction >= 0.6:
        name = "Black"
    elif gray_fraction >= 0.5 or (mean_sat is not None and mean_sat < 0.25 and channel_std < 18):
        name = "Gray"
    else:
        name = _rgb_to_simple_name(rgb)

    is_black = black_fraction >= 0.6
    return {
        "dominant_rgb": rgb,
        "dominant_color_name": name,
        "black_fraction": black_fraction,
        "gray_fraction": gray_fraction,
        "is_black": is_black,
    }


class AgeEstimator:
    """Binary age classifier (Baby vs Adult) built on a ResNet backbone."""

    def __init__(self, weights_path: Optional[Path] = None, device: Optional[str] = None):
        self.available = torch is not None and models is not None
        if not self.available:
            logger.warning("torchvision not available; age estimator disabled.")
            self.trained = False
            return

        backbone_weights = models.ResNet18_Weights.IMAGENET1K_V1
        backbone = models.resnet18(weights=backbone_weights)
        in_features = backbone.fc.in_features
        backbone.fc = torch.nn.Linear(in_features, 2)

        self.device = device or ("cuda" if torch.cuda.is_available() else "cpu")
        self.model = backbone.to(self.device)
        self.preprocess = backbone_weights.transforms()
        self.trained = False

        if weights_path and Path(weights_path).exists():
            state = torch.load(weights_path, map_location=self.device)
            self.model.load_state_dict(state)
            self.trained = True
            logger.info("Loaded age classifier weights from %s", weights_path)
        else:
            # Bias toward "adult" when untrained to avoid random outputs
            with torch.no_grad():
                self.model.fc.bias[:] = torch.tensor([-2.0, 2.0])
        self.model.eval()

    def predict(self, image: Image.Image) -> Tuple[str, float, bool]:
        if not self.available:
            return "adult", 0.0, False
        if not self.trained:
            return "adult", 0.0, False

        tensor = self.preprocess(image).unsqueeze(0).to(self.device)
        with torch.no_grad():
            logits = self.model(tensor)
            probs = torch.softmax(logits, dim=1)[0]
        prob_baby = float(probs[0].item())
        label = "baby" if prob_baby >= 0.5 else "adult"
        confidence = prob_baby if label == "baby" else float(1 - prob_baby)
        return label, confidence, True


def _rgb_to_simple_name(rgb: Iterable[int]) -> str:
    r, g, b = rgb
    brightness = (r + g + b) / 3
    if brightness < 40:
        return "Black"
    if brightness > 220:
        return "White"
    # Hue-based rough mapping
    if r > g and r > b:
        if g > b:
            return "Orange" if brightness > 90 else "Brown"
        return "Red" if brightness > 90 else "Brown"
    if g >= r and g >= b:
        return "Tan" if brightness > 130 else "Brown"
    if b >= r and b >= g:
        return "Gray" if brightness > 90 else "Blue"
    return "Gray"
