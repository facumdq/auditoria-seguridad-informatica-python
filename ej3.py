import hashlib
from pathlib import Path

# =====================================================================
# CONFIGURACIÓN INICIAL
# =====================================================================
ARCHIVOS = [
    Path("potion_felix1.txt"),
    Path("potion_felix2.txt"),
]

HASH_ORIGINAL_ESPERADO = "944a1e869969dd8a4b64ca5e6ebc209a"


def hash_md5_archivo(ruta: Path, tamano_bloque: int = 8192) -> str:
    """Calcula el hash MD5 de un archivo leyéndolo en bloques."""
    md5 = hashlib.md5()
    with ruta.open("rb") as archivo:
        while bloque := archivo.read(tamano_bloque):
            md5.update(bloque)
    return md5.hexdigest()


# =====================================================================
# a) OBTENER EL HASH MD5 DE CADA ARCHIVO
# =====================================================================
print("=" * 60)
print("EJERCICIO 3 - Función hash de archivos e integridad")
print("=" * 60)
print(f"Hash MD5 esperado del original: {HASH_ORIGINAL_ESPERADO}\n")

hashes = {}
for archivo in ARCHIVOS:
    digest = hash_md5_archivo(archivo)
    hashes[archivo.name] = digest
    print(f"{archivo.name}: {digest}")

print()

# =====================================================================
# OMPARAR Y DETECTAR CUÁL COINCIDE CON EL ORIGINAL
# =====================================================================
print("--- COMPARACIÓN CON EL ORIGINAL ---")
coincidencias = []

for nombre, digest in hashes.items():
    coincide = digest.lower() == HASH_ORIGINAL_ESPERADO.lower()
    estado = "COINCIDE" if coincide else "NO coincide"
    print(f"{nombre}: {estado}")
    if coincide:
        coincidencias.append(nombre)

print()
if len(coincidencias) == 1:
    print(f"El archivo que coincide con el original es: {coincidencias[0]}")
elif len(coincidencias) == 0:
    print("Ninguno de los archivos coincide con el hash esperado.")
else:
    print(f"Varios archivos coinciden: {', '.join(coincidencias)}")