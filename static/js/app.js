const dropZone = document.getElementById('drop-zone');
const fileInput = document.getElementById('file-input');
const preview = document.getElementById('preview');


// Handle drag & drop
dropZone.addEventListener('dragover', (e) => {
e.preventDefault();
dropZone.style.background = '#eef2ff';
});


dropZone.addEventListener('dragleave', (e) => {
e.preventDefault();
dropZone.style.background = '#f9f9ff';
});


dropZone.addEventListener('drop', (e) => {
e.preventDefault();
dropZone.style.background = '#f9f9ff';
const files = e.dataTransfer.files;
fileInput.files = files;
showPreview(files);
});


fileInput.addEventListener('change', (e) => {
showPreview(e.target.files);
});


function showPreview(files) {
preview.innerHTML = '';
[...files].forEach(file => {
if (!file.type.startsWith('image/')) return;
const reader = new FileReader();
reader.onload = (e) => {
const img = document.createElement('img');
img.src = e.target.result;
preview.appendChild(img);
};
reader.readAsDataURL(file);
});
}