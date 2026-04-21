-- Tabla de archivos cargados
CREATE TABLE IF NOT EXISTS files (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    filename TEXT,
    filetype TEXT,
    upload_time DATETIME,
    path TEXT
);

-- Tabla de corridas de validación
CREATE TABLE IF NOT EXISTS validations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    excel_file_id INTEGER,
    pdf_file_id INTEGER,
    status TEXT,
    created_at DATETIME,
    completed_at DATETIME,
    FOREIGN KEY(excel_file_id) REFERENCES files(id),
    FOREIGN KEY(pdf_file_id) REFERENCES files(id)
);

-- Resultados por SKU
CREATE TABLE IF NOT EXISTS sku_results (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    validation_id INTEGER,
    sku TEXT,
    page INTEGER,
    result TEXT,
    error_type TEXT,
    expected_value TEXT,
    found_value TEXT,
    confidence REAL,
    FOREIGN KEY(validation_id) REFERENCES validations(id)
);

-- Observaciones generales
CREATE TABLE IF NOT EXISTS observations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    validation_id INTEGER,
    page INTEGER,
    observation TEXT,
    FOREIGN KEY(validation_id) REFERENCES validations(id)
);
