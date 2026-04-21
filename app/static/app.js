
const API_BASE = "/api";

async function uploadFile(file, type) {
  const formData = new FormData();
  formData.append("file", file);
  const endpoint = type === "excel" ? `${API_BASE}/upload/excel` : `${API_BASE}/upload/pdf`;
  const res = await fetch(endpoint, {
    method: "POST",
    body: formData
  });
  if (!res.ok) throw new Error(`Error subiendo archivo ${type}`);
  return (await res.json()).file_id;
}

async function startValidation(excelId, pdfId) {
  const res = await fetch(`${API_BASE}/validate/`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ excel_file_id: excelId, pdf_file_id: pdfId })
  });
  if (!res.ok) throw new Error("Error iniciando validación");
  return await res.json();
}

async function fetchHistory() {
  const res = await fetch(`${API_BASE}/history/`);
  if (!res.ok) throw new Error("Error obteniendo historial");
  return await res.json();
}

async function fetchReport(validationId) {
  const res = await fetch(`${API_BASE}/report/${validationId}`);
  if (!res.ok) throw new Error("Error obteniendo reporte");
  return await res.json();
}

function renderHistory(history) {
  const container = document.getElementById("history");
  if (!history || !history.length) {
    container.innerHTML = "<em>No hay validaciones previas.</em>";
    return;
  }
  container.innerHTML = `<ul class="list-group">${history.map(item =>
    `<li class="list-group-item d-flex justify-content-between align-items-center">
      <span>ID: ${item.validation_id} - Estado: ${item.status}</span>
      <button class="btn btn-sm btn-info" onclick="showReport(${item.validation_id})">Ver Reporte</button>
    </li>`).join("")}</ul>`;
}

async function showReport(validationId) {
  document.getElementById("report").innerText = "Cargando reporte...";
  try {
    const data = await fetchReport(validationId);
    document.getElementById("report").innerHTML = `<h3>Reporte</h3><pre>${JSON.stringify(data, null, 2)}</pre>`;
  } catch (e) {
    document.getElementById("report").innerText = e.message;
  }
}

window.showReport = showReport; // Para acceso global desde HTML

document.getElementById('upload-form').onsubmit = async function(e) {
  e.preventDefault();
  document.getElementById('results').innerText = 'Subiendo archivos...';
  try {
    const excelFile = document.getElementById('excel').files[0];
    const pdfFile = document.getElementById('pdf').files[0];
    if (!excelFile || !pdfFile) throw new Error("Selecciona ambos archivos");
    const excelId = await uploadFile(excelFile, "excel");
    const pdfId = await uploadFile(pdfFile, "pdf");
    document.getElementById('results').innerText = 'Archivos subidos. Validando...';
    const result = await startValidation(excelId, pdfId);
    document.getElementById('results').innerHTML = `<b>Validación completada</b><br>ID: ${result.validation_id} - Estado: ${result.status}`;
    loadHistory();
  } catch (err) {
    document.getElementById('results').innerText = err.message;
  }
};

async function loadHistory() {
  document.getElementById("history").innerText = "Cargando historial...";
  try {
    const data = await fetchHistory();
    renderHistory(data.history);
  } catch (e) {
    document.getElementById("history").innerText = e.message;
  }
}

document.getElementById("refresh-history").onclick = loadHistory;

window.onload = loadHistory;
