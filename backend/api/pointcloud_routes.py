
from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse
from pathlib import Path

from modules.pointcloud_generator import generate_point_cloud

router = APIRouter()

BASE_DIR = Path(__file__).resolve().parents[1]

IMAGE_PATH = BASE_DIR / "input" / "input_image.png"

DEPTH_PATH = (BASE_DIR / "output" / "depth_maps" / "depth_raw.npy")

OUTPUT_DIR = BASE_DIR / "output" / "point_clouds"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

PLY_PATH = OUTPUT_DIR / "reconstruction.ply"


@router.post("/generate-pointcloud")
def create_pointcloud():

    if not IMAGE_PATH.exists():
        raise HTTPException(404, "Upload an image first")

    if not DEPTH_PATH.exists():
        raise HTTPException(404, "Generate a depth map first")

    try:

        points, colors = generate_point_cloud(IMAGE_PATH,DEPTH_PATH,PLY_PATH,stride=4)

        return {
            "message": "Point cloud generated successfully",
            "point_count": int(len(points)),
            "viewer_url": "/pointcloud-data",
            "download_url": "/download-ply"
        }

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )



@router.get("/pointcloud-data")
def get_pointcloud_data():

    if not PLY_PATH.exists():
        raise HTTPException(
            status_code=404,
            detail="Generate point cloud first"
        )

    import open3d as o3d
    import numpy as np

    cloud = o3d.io.read_point_cloud(str(PLY_PATH))

    points = np.asarray(cloud.points)
    colors = np.asarray(cloud.colors)

    if len(points) == 0:
        raise HTTPException(
            status_code=500,
            detail="Point cloud contains no points"
        )

    return {
        "points": points.tolist(),
        "colors": colors.tolist()
    }


@router.get("/download-ply")
def download_ply():

    if not PLY_PATH.exists():
        raise HTTPException(404, "Point cloud not generated")

    return FileResponse(
        PLY_PATH,
        media_type="application/octet-stream",
        filename="reconstruction.ply"
    )
