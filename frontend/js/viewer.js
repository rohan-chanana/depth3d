import * as THREE from "three";

import { OrbitControls } from
    "https://cdn.jsdelivr.net/npm/three@0.160.0/examples/jsm/controls/OrbitControls.js";

console.log("Three.js successfully loaded!");
const viewer = document.getElementById("pointCloudViewer");
const pointCloudButton = document.getElementById("pointCloudButton");

let scene;
let camera;
let renderer;
let controls;


function initializeViewer() {

    scene = new THREE.Scene();
    scene.background = new THREE.Color(0x111827);

    camera = new THREE.PerspectiveCamera(
        60,
        viewer.clientWidth / viewer.clientHeight,
        0.01,
        1000
    );

    camera.position.set(0, 0, 7);

    renderer = new THREE.WebGLRenderer({
        antialias: true
    });

    renderer.setPixelRatio(
        Math.min(window.devicePixelRatio, 2)
    );

    renderer.setSize(
        viewer.clientWidth,
        viewer.clientHeight
    );

    viewer.replaceChildren(renderer.domElement);

    controls = new OrbitControls(
        camera,
        renderer.domElement
    );

    controls.enableDamping = true;

    scene.add(new THREE.AxesHelper(2));

    animate();

}


function animate() {

    requestAnimationFrame(animate);

    controls.update();

    renderer.render(scene, camera);

}


function displayPointCloud(data) {

    const previous = scene.getObjectByName("pointCloud");

    if (previous) {
        scene.remove(previous);
        previous.geometry.dispose();
        previous.material.dispose();
    }

    const positions = new Float32Array(
        data.points.length * 3
    );

    const colors = new Float32Array(
        data.colors.length * 3
    );

    data.points.forEach((point, index) => {

        positions[index * 3] = point[0];
        positions[index * 3 + 1] = point[1];
        positions[index * 3 + 2] = -point[2];

        colors[index * 3] = data.colors[index][0];
        colors[index * 3 + 1] = data.colors[index][1];
        colors[index * 3 + 2] = data.colors[index][2];

    });

    const geometry = new THREE.BufferGeometry();

    geometry.setAttribute(
        "position",
        new THREE.BufferAttribute(positions, 3)
    );

    geometry.setAttribute(
        "color",
        new THREE.BufferAttribute(colors, 3)
    );

    geometry.computeBoundingSphere();

    const material = new THREE.PointsMaterial({
        size: 0.025,
        vertexColors: true,
        sizeAttenuation: true
    });

    const pointCloud = new THREE.Points(
        geometry,
        material
    );

    pointCloud.name = "pointCloud";

    scene.add(pointCloud);

    const center = geometry.boundingSphere.center;

    controls.target.copy(center);
    camera.position.set(
        center.x,
        center.y,
        center.z + 7
    );

    controls.update();

}


async function generatePointCloud() {

    pointCloudButton.disabled = true;
    pointCloudButton.textContent = "Generating 3D Point Cloud...";

    try {

        const response = await fetch(
            "/generate-pointcloud",
            { method: "POST" }
        );

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.detail || "Generation failed");
        }

        const dataResponse = await fetch(result.viewer_url);

        if (!dataResponse.ok) {
            throw new Error("Unable to load point cloud data");
        }

        const data = await dataResponse.json();

        displayPointCloud(data);

        console.log("Point count:", result.point_count);

        alert(
            `3D point cloud generated! ${result.point_count} points`
        );

    } catch (error) {

        console.error(error);
        alert(error.message);

    } finally {

        pointCloudButton.disabled = false;
        pointCloudButton.textContent = "Generate 3D Point Cloud";

    }

}


pointCloudButton.addEventListener(
    "click",
    generatePointCloud
);


initializeViewer();


window.addEventListener("resize", () => {

    if (!renderer) return;

    const width = viewer.clientWidth;
    const height = viewer.clientHeight;

    camera.aspect = width / height;
    camera.updateProjectionMatrix();

    renderer.setSize(width, height);

});
