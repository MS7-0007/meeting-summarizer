const API_URL = "http://localhost:8000/summarize";

const audioInput = document.getElementById("audioInput");
const chooseBtn = document.getElementById("chooseBtn");
const fileLabel = document.getElementById("fileLabel");
const summarizeBtn = document.getElementById("summarizeBtn");
const statusEl = document.getElementById("status");
const resultsEl = document.getElementById("results");
const summaryOutput = document.getElementById("summaryOutput");
const transcriptOutput = document.getElementById("transcriptOutput");
const dropZone = document.getElementById("dropZone");

let selectedFile = null;

chooseBtn.addEventListener("click", () => audioInput.click());

audioInput.addEventListener("change", () => {
  if (audioInput.files.length > 0) {
    selectedFile = audioInput.files[0];
    fileLabel.textContent = `Selected: ${selectedFile.name}`;
    summarizeBtn.disabled = false;
  }
});

if (dropZone) {
  dropZone.addEventListener("dragover", (e) => {
    e.preventDefault();
    dropZone.classList.add("dragover");
  });

  dropZone.addEventListener("dragleave", () => {
    dropZone.classList.remove("dragover");
  });

  dropZone.addEventListener("drop", (e) => {
    e.preventDefault();
    dropZone.classList.remove("dragover");
    if (e.dataTransfer.files.length > 0) {
      selectedFile = e.dataTransfer.files[0];
      fileLabel.textContent = `Selected: ${selectedFile.name}`;
      summarizeBtn.disabled = false;
    }
  });
}

summarizeBtn.addEventListener("click", async () => {
  if (!selectedFile) return;

  summarizeBtn.disabled = true;
  resultsEl.classList.add("hidden");
  statusEl.textContent = "Uploading and transcribing... this can take a minute.";

  const formData = new FormData();
  formData.append("file", selectedFile);

  try {
    const response = await fetch(API_URL, {
      method: "POST",
      body: formData,
    });

    if (!response.ok) {
      const errorData = await response.json().catch(() => ({}));
      throw new Error(errorData.detail || `Request failed (${response.status})`);
    }

    const data = await response.json();

    summaryOutput.textContent = data.summary;
    transcriptOutput.textContent = data.transcript;
    resultsEl.classList.remove("hidden");
    statusEl.textContent = "Done";
  } catch (err) {
    statusEl.textContent = `Error: ${err.message}`;
  } finally {
    summarizeBtn.disabled = false;
  }
});
