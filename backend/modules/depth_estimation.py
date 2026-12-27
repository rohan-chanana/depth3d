"""
Depth Estimation Module

Integration of Depth Anything V2.

Original implementation:
https://github.com/DepthAnything/Depth-Anything-V2

This file contains a custom wrapper for loading the
model, managing inference, and generating depth maps.
"""

import torch
import cv2
import numpy as np
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
REPO_PATH = PROJECT_ROOT / "Depth-Anything-V2"

sys.path.insert(0, str(REPO_PATH))

from depth_anything_v2.dpt import DepthAnythingV2


class DepthEstimator:

    def __init__(self):

        self.device = (
            "cuda" if torch.cuda.is_available() else "cpu"
        )

        print(f"Initializing Depth Anything V2 on {self.device}")

        model_config = {
            "encoder": "vits",
            "features": 64,
            "out_channels": [48, 96, 192, 384]
        }

        self.model = DepthAnythingV2(**model_config)

        checkpoint_path = (PROJECT_ROOT/"backend"/"models"/"checkpoints"/"depth_anything_v2_vits.pth")

        if not checkpoint_path.exists():
            raise FileNotFoundError(
                f"Checkpoint missing: {checkpoint_path}"
            )

        state_dict = torch.load(
            checkpoint_path,
            map_location="cpu",
            weights_only=True
        )

        self.model.load_state_dict(state_dict)
        self.model = self.model.to(self.device)
        self.model.eval()

        print("Depth Anything V2 loaded successfully!")

    def predict(self, image_path):

        image = cv2.imread(str(image_path))

        if image is None:
            raise ValueError("Unable to read input image")

        with torch.inference_mode():
            depth = self.model.infer_image(image)

        depth_visual = cv2.normalize(depth,None,0,255,cv2.NORM_MINMAX)

        depth_visual = depth_visual.astype(np.uint8)

        return depth, depth_visual
