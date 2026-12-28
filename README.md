# RGB to 3D Point Cloud

An image-based **3D Point Cloud Generation System** that transforms standard 2D RGB images into 3D spatial representations using depth estimation and point cloud reconstruction.

Built with **Python, FastAPI, and computer vision technologies**, this project provides a modular pipeline for image processing, depth generation, and 3D point cloud creation through an interactive web interface.

---

## Overview

A standard RGB image contains rich visual information but lacks explicit depth information required for 3D reconstruction.

This project explores the conversion of 2D images into 3D point clouds by combining image processing, depth estimation, and spatial reconstruction techniques.

The system accepts an RGB image, processes it through dedicated image and depth APIs, and generates a 3D point cloud that represents the scene in three-dimensional space.

The generated point cloud can be used for 3D visualization, scene understanding, and further geometric processing.

---

## Key Features

- **RGB Image Input:** Accepts standard 2D images as input for 3D reconstruction.
- **Depth Estimation:** Uses a dedicated depth processing module to obtain depth information from RGB images.
- **3D Point Cloud Generation:** Converts image pixels and depth information into 3D spatial coordinates.
- **Modular API Architecture:** Separates image processing, depth estimation, and point cloud generation into independent API modules.
- **REST API Integration:** Provides structured endpoints through FastAPI.
- **Web-Based Interface:** Offers a browser-based interface for interacting with the reconstruction pipeline.
- **Health Monitoring:** Includes an API health endpoint to verify application availability.

---

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Backend Framework | FastAPI |
| Image Processing | Computer Vision |
| Depth Processing | Depth Anything V2 |
| 3D Representation | Point Clouds |
| API Communication | REST API |
| Frontend | HTML, CSS, JavaScript |
| Server | Uvicorn |

---

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/rohan-chanana/depth3d.git

cd depth3d
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it:

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r backend/requirements.txt
```

### 4. Download the Depth Anything V2 Implementation

This project uses selected components from the official Depth Anything V2 repository.

Clone the original repository:

```bash
git clone https://github.com/DepthAnything/Depth-Anything-V2.git
```

Follow its official installation instructions and ensure that the model implementation is accessible to the backend.

### 5. Download the Pretrained Model Checkpoint

Download the Depth Anything V2 Small (ViT-S) pretrained checkpoint from the official repository.

Create the checkpoint directory:

```bash
mkdir -p backend/models/checkpoints
```

Place the downloaded checkpoint at:

```text
backend/
└── models/
    └── checkpoints/
        └── depth_anything_v2_vits.pth
```

### 6. Start the FastAPI Server

From the project root:

```bash
uvicorn backend.main:app --reload
```

If running from inside the backend directory:

```bash
uvicorn main:app --reload
```

### 7. Access the Application

Open the web interface:

```text
http://127.0.0.1:8000
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

---

## Applications

- 3D scene reconstruction from RGB images.
- Computer vision and spatial understanding.
- Robotics and autonomous systems research.
- 3D visualization and geometric analysis.
- Image-based depth perception experiments.

---

## Model Checkpoint (Pretrained Weights)

This project uses the pretrained **Depth Anything V2 Small (ViT-S)** model for monocular depth estimation.

The pretrained model checkpoint is required to run depth estimation but is not included in this repository due to its file size.

**Checkpoint Details:**

- Model: Depth Anything V2
- Encoder: ViT-S (Small)
- File Name: `depth_anything_v2_vits.pth`
- Expected Location: `backend/models/checkpoints/`

**Setup Instructions:**

1. Download the pretrained ViT-S checkpoint from the official [Depth Anything V2 repository](https://github.com/DepthAnything/Depth-Anything-V2).
2. Create the checkpoint directory if it does not exist:

   ```bash
   mkdir -p backend/models/checkpoints
   ```

3. Place the downloaded checkpoint inside that directory.

The application loads the checkpoint during model initialization.

**Note:** The checkpoint must be downloaded separately before running the depth estimation module.

---

## Third-Party Code and Acknowledgements

### Depth Anything V2

This project integrates the official **Depth Anything V2 (Small / ViT-S)** implementation for monocular depth estimation.

**Original Repository:**  
https://github.com/DepthAnything/Depth-Anything-V2

**Original Authors:** Depth Anything V2 contributors

**Model Used:** Depth Anything V2 - Small (ViT-S)

**Purpose:** Generating depth maps from input RGB images.

### Upstream Components

The project uses selected components from the original Depth Anything V2 implementation, including:

| Component | Purpose |
|---|---|
| `dinov2.py` | DINOv2 vision encoder |
| `dpt.py` | Dense Prediction Transformer architecture |
| `dinov2_layers/` | Supporting neural network layers |
| `util/` | Supporting model utilities |

These components provide the underlying model architecture and supporting functionality for depth estimation.

The model is integrated into the project through a custom Python wrapper and connected to the FastAPI backend.

The original implementation and pretrained model weights are credited to their respective authors. Applicable upstream copyright notices and license requirements are retained.

**License:** The Depth Anything V2 implementation is distributed under the Apache License 2.0. Refer to the original repository for complete license terms and notices.

Original repository: https://github.com/DepthAnything/Depth-Anything-V2
