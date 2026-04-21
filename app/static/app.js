document.getElementById('upload-form').onsubmit = async function(e) {
  e.preventDefault();
  // Subir archivos y lanzar validación
  // ...código...
  document.getElementById('results').innerText = 'Validando...';
};
