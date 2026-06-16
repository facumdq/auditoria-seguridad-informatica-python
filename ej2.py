import os
from cryptography.hazmat.decrepit.ciphers import modes as modes_decrepit
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding

# =====================================================================
# CONFIGURACIÓN INICIAL
# =====================================================================

# mensaje_original = b"Expecto Patronum"
mensaje_original = b"Expecto Patronum Expecto Patronum"
clave = b"12345678901234567890123456789012"

iv = os.urandom(16)
# iv_cbc = os.urandom(16)
# iv_ofb = os.urandom(16)
# iv_cfb = os.urandom(16)

iv_cbc = iv
iv_ofb = iv
iv_cfb = iv

def cifrar_aes(mensaje: bytes, clave: bytes, modo: str, iv: bytes | None = None) -> bytes:
    """Cifra un mensaje con AES en el modo indicado."""
    if modo in ("CBC", "ECB"):
        padder = padding.PKCS7(128).padder()
        mensaje_preparado = padder.update(mensaje) + padder.finalize()
    else:
        mensaje_preparado = mensaje

    if modo == "CBC":
        mode = modes.CBC(iv)
    elif modo == "OFB":
        mode = modes_decrepit.OFB(iv)
    elif modo == "CFB":
        mode = modes_decrepit.CFB(iv)
    elif modo == "ECB":
        mode = modes.ECB()

    cipher = Cipher(algorithms.AES(clave), mode)
    encryptor = cipher.encryptor()
    return encryptor.update(mensaje_preparado) + encryptor.finalize()


# =====================================================================
# CIFRADO EN CADA MODO (con IV distinto cuando corresponda)
# =====================================================================
modos_config = [
    ("CBC", iv_cbc),
    ("OFB", iv_ofb),
    ("CFB", iv_cfb),
    ("ECB", None),
]

criptogramas = {}

print("=" * 60)
print("EJERCICIO 2 - Comparación de modos de operación en AES")
print("=" * 60)
print(f"Mensaje original : {mensaje_original.decode()}")
print(f"Clave (32 bytes): {clave.decode()}\n")

for modo, iv in modos_config:
    criptograma = cifrar_aes(mensaje_original, clave, modo, iv)
    criptogramas[modo] = criptograma

    print(f"--- Modo {modo} ---")
    if iv is not None:
        print(f"IV (hex)         : {iv.hex()}")
    else:
        print("IV               : No aplica (ECB no utiliza IV)")
    print(f"Criptograma (hex): {criptograma.hex()}")
    print(f"Longitud         : {len(criptograma)} bytes\n")


# =====================================================================
# d) COMPARACIÓN Y EXPLICACIÓN
# =====================================================================
print("=" * 60)
print("COMPARACIÓN DE RESULTADOS")
print("=" * 60)

for modo_a, modo_b in [("CBC", "OFB"), ("CBC", "CFB"), ("CBC", "ECB"), ("OFB", "CFB")]:
    iguales = criptogramas[modo_a] == criptogramas[modo_b]
    print(f"{modo_a} vs {modo_b}: {'IGUALES' if iguales else 'DIFERENTES'}")