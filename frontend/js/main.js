
const imageInput = document.getElementById("imageInput");
const uploadButton = document.getElementById("uploadButton");
const imagePreview = document.getElementById("imagePreview");

let selectedImage = null;

imageInput.addEventListener("change", (event) => {

    const file = event.target.files[0];

    if (!file) return;

    if (!["image/jpeg", "image/png"].includes(file.type)) {
        alert("Please select a JPG or PNG image.");
        return;
    }

    selectedImage = file;

    imagePreview.src = URL.createObjectURL(file);

});

uploadButton.addEventListener("click", async () => {

    if (!selectedImage) {
        alert("Please select an image first.");
        return;
    }

    const formData = new FormData();

    formData.append("file", selectedImage);

    try {

        const response = await fetch(
            "http://127.0.0.1:8000/upload-image",
            {
                method: "POST",
                body: formData
            }
        );

        if (!response.ok) {
            throw new Error("Upload failed");
        }

        const result = await response.json();

        alert(result.message);

    } catch (error) {

        console.error(error);
        alert("Could not upload image. Check the backend.");

    }

});

const depthButton = document.getElementById("depthButton");
const depthPreview = document.getElementById("depthPreview");

depthButton.addEventListener("click", async () => {

    depthButton.disabled = true;
    depthButton.textContent = "Generating Depth...";

    try {

        const response = await fetch(
            "/generate-depth",
            {
                method: "POST"
            }
        );

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.detail || "Depth generation failed");
        }

        depthPreview.src =
            result.depth_map_url + "?t=" + Date.now();

        console.log("Depth estimation:", result);

        alert("Depth map generated successfully!");

    } catch (error) {

        console.error(error);
        alert(error.message);

    } finally {

        depthButton.disabled = false;
        depthButton.textContent = "Generate Depth Map";

    }

});
