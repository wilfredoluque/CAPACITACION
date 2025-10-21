import sqlite3

# Conexión a la base de datos
conn = sqlite3.connect("institut.db")

# Creación de tablas
conn.execute("""
    CREATE TABLE IF NOT EXISTS cursos(
        id INTEGER PRIMARY KEY,
        descripcion TEXT NOT NULL,
        horas INTEGER NOT NULL
    )
""")

conn.execute("""
    CREATE TABLE IF NOT EXISTS estudiantes (
        id INTEGER PRIMARY KEY,
        nombre TEXT NOT NULL,
        apellidos TEXT NOT NULL,
        fecha_nacimiento DATE,
        email TEXT,
        telefono TEXT
    )
""")

conn.execute("""
    CREATE TABLE IF NOT EXISTS inscripciones (
        id INTEGER PRIMARY KEY,
        fecha TEXT NOT NULL,
        curso_id INTEGER NOT NULL,
        estudiante_id INTEGER NOT NULL,
        FOREIGN KEY (curso_id) REFERENCES cursos(id),
        FOREIGN KEY (estudiante_id) REFERENCES estudiantes(id)
    )
""")

# Insertar datos de ejemplo solo si no existen
conn.execute("""
    INSERT OR IGNORE INTO cursos (id, descripcion, horas)
    VALUES (1, 'Python nivel pro', 40)
""")

conn.execute("""
    INSERT OR IGNORE INTO cursos (id, descripcion, horas)
    VALUES (2, 'Desarrollo Web con HTML y CSS', 30)
""")

conn.execute("""
    INSERT OR IGNORE INTO estudiantes (id, nombre, apellidos, fecha_nacimiento, email, telefono)
    VALUES (1, 'Wilfredo', 'Luque', '2004-02-01', 'wilfredo@example.com', '+59170000000')
""")

# Insertar inscripciones
conn.execute("""
    INSERT OR IGNORE INTO inscripciones (id, fecha, estudiante_id, curso_id)
    VALUES (1, '2025-10-31', 1, 1)
""")

conn.execute("""
    INSERT OR IGNORE INTO inscripciones (id, fecha, estudiante_id, curso_id)
    VALUES (2, '2025-10-31', 1, 2)
""")

conn.commit()

# Mostrar datos
print("\nCURSOS")
cursor = conn.execute("SELECT * FROM cursos")
for row in cursor:
    print(row)

print("\nESTUDIANTES")
cursor = conn.execute("SELECT * FROM estudiantes")
for fila in cursor:
    print(fila)

print("\nINSCRIPCIONES")
cursor = conn.execute("SELECT * FROM inscripciones")
for fila in cursor:
    print(fila)

conn.close()
