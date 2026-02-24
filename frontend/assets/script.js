// 

async function uploadImage() {
    const fileInput = document.getElementById('fileInput');
    const file = fileInput.files[0];

    if (!file) {
        alert("Please select an image.");
        return;
    }

    // Show preview
    const preview = document.getElementById('preview');
    preview.src = URL.createObjectURL(file);
    preview.style.display = "block";

    const formData = new FormData();
    formData.append('file', file);

    try {
        const response = await fetch('/predict', {
            method: 'POST',
            body: formData
        });

        if (!response.ok) {
            alert("Prediction failed!");
            return;
        }

        const data = await response.json();

        // Assuming backend returns Stage1, Stage2, Stage3, and confidence
        document.getElementById('stage1').textContent = data.stage1 || data.predicted_label;
        document.getElementById('stage2').textContent = data.stage2 || data.predicted_label;
        document.getElementById('stage3').textContent = data.stage3 || data.predicted_label;
        document.getElementById('confidence').textContent = (data.confidence * 100).toFixed(2) + "%";

        // Show prediction container
        document.getElementById('prediction').style.display = "block";

    } catch (err) {
        console.error(err);
        alert("Error uploading image!");
    }
}