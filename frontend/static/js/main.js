// Auto dismiss alerts after 4 seconds
document.addEventListener('DOMContentLoaded', function () {
    setTimeout(function () {
        document.querySelectorAll('.alert').forEach(function (alert) {
            const bsAlert = bootstrap.Alert.getOrCreateInstance(alert);
            bsAlert.close();
        });
    }, 4000);

    // Drag and drop for upload area
    const uploadArea = document.getElementById('uploadArea');
    const imageInput = document.getElementById('imageInput');

    if (uploadArea && imageInput) {
        uploadArea.addEventListener('dragover', function (e) {
            e.preventDefault();
            uploadArea.classList.add('bg-light');
        });

        uploadArea.addEventListener('dragleave', function () {
            uploadArea.classList.remove('bg-light');
        });

        uploadArea.addEventListener('drop', function (e) {
            e.preventDefault();
            uploadArea.classList.remove('bg-light');
            const file = e.dataTransfer.files[0];
            if (file) {
                imageInput.files = e.dataTransfer.files;
                showPreview(file);
            }
        });
    }
});

function showPreview(file) {
    const reader = new FileReader();
    reader.onload = function (e) {
        const preview = document.getElementById('imagePreview');
        const img = document.getElementById('previewImg');
        const name = document.getElementById('fileName');
        if (preview && img) {
            img.src = e.target.result;
            name.textContent = file.name;
            preview.classList.remove('d-none');
        }
    };
    reader.readAsDataURL(file);
}
