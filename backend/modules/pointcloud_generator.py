
import cv2
import numpy as np
import open3d as o3d

def generate_point_cloud(image_path,depth_path,output_path,stride=4):

    image = cv2.imread(str(image_path))

    if image is None:
        raise ValueError("Unable to read RGB image")

    image = cv2.cvtColor(image,cv2.COLOR_BGR2RGB)
    depth = np.load(str(depth_path)).astype(np.float32)
    height, width = depth.shape

    if image.shape[:2] != (height, width):
        image = cv2.resize(image,(width, height),interpolation=cv2.INTER_LINEAR)

    depth_min = np.nanmin(depth)
    depth_max = np.nanmax(depth)

    depth_normalized = ((depth - depth_min) / (depth_max - depth_min + 1e-8))

    fx = width
    fy = width
    cx = width / 2.0
    cy = height / 2.0

    v, u = np.mgrid[0:height:stride, 0:width:stride]

    sampled_depth = depth_normalized[::stride, ::stride]
    sampled_colors = image[::stride, ::stride]

    z = 1.0 + (1.0 - sampled_depth) * 4.0

    x = (u - cx) * z / fx
    y = -(v - cy) * z / fy

    points = np.stack([x, y, z],axis=-1).reshape(-1, 3)
    colors = (sampled_colors.reshape(-1, 3).astype(np.float32)/ 255.0)
    valid = ( np.isfinite(points).all(axis=1) & np.isfinite(colors).all(axis=1))

    points = points[valid]
    colors = colors[valid]

    if len(points) == 0:
        raise ValueError("No valid 3D points generated")

    point_cloud = o3d.geometry.PointCloud()
    point_cloud.points = o3d.utility.Vector3dVector(points)
    point_cloud.colors = o3d.utility.Vector3dVector(colors)

    success = o3d.io.write_point_cloud(str(output_path),point_cloud)

    if not success:
        raise RuntimeError("Failed to export PLY file")

    return points, colors
