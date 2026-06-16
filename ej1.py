import os
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding

# =====================================================================
# CONFIGURACIÓN INICIAL
# =====================================================================
mensaje_original = b"Expecto Patronum"

clave = b"12345678901234567890123456789012"
iv = os.urandom(16)


# =====================================================================
# PROCESO DE CIFRADO
# =====================================================================

# 1. Aplicar Padding (PKCS7) para completar el bloque de 16 bytes
padder = padding.PKCS7(128).padder()
mensaje_con_padding = padder.update(mensaje_original) + padder.finalize()

# 2. Configurar el cifrador AES-256 en modo CBC
cipher_encrypt = Cipher(algorithms.AES(clave), modes.CBC(iv))
encryptor = cipher_encrypt.encryptor()

# 3. Cifrar el mensaje
criptograma = encryptor.update(mensaje_con_padding) + encryptor.finalize()

# =====================================================================
# PROCESO DE DESCIFRADO
# =====================================================================

# 1. Configurar el descifrador con la misma clave y el mismo IV
cipher_decrypt = Cipher(algorithms.AES(clave), modes.CBC(iv))
decryptor = cipher_decrypt.decryptor()

# 2. Descifrar el criptograma (el resultado mantiene el padding)
mensaje_desencriptado_con_padding = decryptor.update(criptograma) + decryptor.finalize()

# 3. Remover el Padding (Unpadding) para recuperar el texto limpio
unpadder = padding.PKCS7(128).unpadder()
mensaje_final = unpadder.update(mensaje_desencriptado_con_padding) + unpadder.finalize()

# =====================================================================
# MOSTRAR RESULTADOS
# =====================================================================
print("=" * 60)
print("EJERCICIO 1 - Cifrado AES en modo CBC")
print("=" * 60)
print(f"Texto plano original : {mensaje_original.decode()}")
print(f"Clave utilizada        : {clave.decode()}")
print(f"IV utilizado (hex)     : {iv.hex()}")
print(f"Texto cifrado (hex)    : {criptograma.hex()}")
print(f"Texto descifrado       : {mensaje_final.decode()}")

if mensaje_final == mensaje_original:
    print("\n¡Comprobación exitosa! El texto descifrado coincide con el original.")
else:
    print("\nError: El texto descifrado no coincide con el original.")