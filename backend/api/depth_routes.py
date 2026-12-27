
from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse
from pathlib import Path
import cv2

from modules.depth_estimation import DepthEstimator

router = APIRouter()

BASE_DIR = Path(__file__).resolve().parents[1]

INPUT_PATH = BASE_DIR / "input" / "input_image.png"

OUTPUT_DIR = BASE_DIR / "output" / "depth_maps"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

DEPTH_PATH = OUTPUT_DIR / "depth_map.png"

estimator = DepthEstimator()

import numpy as np
@router.post("/generate-depth")
def generate_depth():

    if not INPUT_PATH.exists():
        raise HTTPException(
            status_code=404,
            detail="Please upload an image first"
        )

    try:

        depth, depth_visual = estimator.predict(INPUT_PATH)

        success = cv2.imwrite(str(DEPTH_PATH),depth_visual)
        
        raw_depth_path = OUTPUT_DIR / "depth_raw.npy"

        np.save(raw_depth_path, depth)

        if not success:
            raise RuntimeError("Could not save depth map")

        return {
            "message": "Depth map generated successfully",
            "depth_map_url": "/depth-map",
            "width": int(depth.shape[1]),
            "height": int(depth.shape[0])
        }

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


@router.get("/depth-map")
def get_depth_map():

    if not DEPTH_PATH.exists():
        raise HTTPException(
            status_code=404,
            detail="Depth map not found"
        )

    return FileResponse(
        DEPTH_PATH,
        media_type="image/png"
    )
