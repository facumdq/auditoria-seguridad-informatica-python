import hashlib

# =====================================================================
# FUNCIÓN DE HASH
# =====================================================================
def hash_sha256(texto: str) -> str:
    """Calcula el hash SHA-256 de un texto (codificado en UTF-8)."""
    return hashlib.sha256(texto.encode("utf-8")).hexdigest()


# =====================================================================
# TEXTOS ORIGINAL Y VARIANTES
# =====================================================================
texto_original = "Juro solemnemente que mis intenciones no son buenas"

variantes = {
    "Original": texto_original,
    "Variante 1 (punto final)": "Juro solemnemente que mis intenciones no son buenas.",
    "Variante 2 (B mayúscula)": "Juro solemnemente que mis intenciones no son Buenas",
    "Variante 3 (j minúscula)": "juro solemnemente que mis intenciones no son buenas",
    "Variante 4 (malas)": "Juro solemnemente que mis intenciones no son malas",
}

# =====================================================================
# MOSTRAR TODOS LOS HASHES
# =====================================================================
print("=" * 70)
print("EJERCICIO 4 - Verificación de integridad con SHA-256")
print("=" * 70)

hashes = {}
for nombre, texto in variantes.items():
    digest = hash_sha256(texto)
    hashes[nombre] = digest
    print(f"\n--- {nombre} ---")
    print(f"Texto: {texto!r}")
    print(f"SHA-256: {digest}")

# =====================================================================
# COMPARACIÓN VISUAL Y EXPLICACIÓN
# =====================================================================
print("\n" + "=" * 70)
print("COMPARACIÓN VISUAL")
print("=" * 70)

referencia = hashes["Original"]
print(f"\nHash original:\n  {referencia}\n")

for nombre, digest in hashes.items():
    if nombre == "Original":
        continue
    iguales = sum(a == b for a, b in zip(referencia, digest))
    print(f"{nombre}:")
    print(f"  {digest}")
    print(f"  Caracteres coincidentes con el original: {iguales}/64\n")

# =====================================================================
# ENTRADA POR TECLADO
# =====================================================================
print("=" * 70)
print("MODO INTERACTIVO - Calcular SHA-256 de un texto ingresado")
print("=" * 70)
print("Escribe un texto y presione enter (línea vacía para salir).\n")

while True:
    texto_usuario = input("Texto: ")
    if texto_usuario == "":
        print("Fin del programa.")
        break
    print(f"SHA-256: {hash_sha256(texto_usuario)}\n")
