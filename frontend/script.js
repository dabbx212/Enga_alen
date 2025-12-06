const analyzeBtn = document.getElementById('analyzeBtn');
const fileInput = document.getElementById('fileInput');
const statusDiv = document.getElementById('status');
const preview = document.getElementById('preview');
const labelsSpan = document.getElementById('labels');
const storyArea = document.getElementById('story');

analyzeBtn.addEventListener('click', async () => {
  const file = fileInput.files[0];
  if (!file) {
    statusDiv.textContent = 'Please choose an image file first.';
    return;
  }

  preview.src = URL.createObjectURL(file);
  statusDiv.textContent = 'Uploading and analyzing...';

  const form = new FormData();
  form.append('file', file);

  try {
    const res = await fetch('http://127.0.0.1:8000/analyze-image/', {
      method: 'POST',
      body: form,
    });

    if (!res.ok) {
      const txt = await res.text();
      statusDiv.textContent = 'Error: ' + res.status + ' ' + txt;
      return;
    }

    const data = await res.json();
    labelsSpan.textContent = (data.labels || []).join(', ');
    storyArea.value = data.story || JSON.stringify(data, null, 2);
    statusDiv.textContent = 'Done.';
  } catch (err) {
    statusDiv.textContent = 'Request failed: ' + err;
  }
});
