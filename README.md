# Auditoría y Seguridad Informática — Laboratorio en Python

Ejercicios prácticos de criptografía e integridad desarrollados en Python para la materia **Auditoría y Seguridad Informática**. Incluyen cifrado simétrico moderno (AES), funciones hash y cifrado clásico (César).

## Requisitos

- Python 3.10 o superior
- Librería `cryptography` (ejercicios 1 y 2)

```bash
python3 -m pip install cryptography
```

Los ejercicios 3, 4 y 5 usan únicamente la biblioteca estándar de Python.

## Estructura del repositorio

| Archivo | Tema |
|---------|------|
| `ej1.py` | Cifrado y descifrado AES-256 en modo CBC |
| `ej2.py` | Comparación de modos de operación AES (CBC, OFB, CFB, ECB) |
| `ej3.py` | Hash MD5 de archivos y verificación de integridad |
| `ej4.py` | Hash SHA-256 y efecto avalancha en textos similares |
| `ej5.py` | Cifrado César y ataque por fuerza bruta |
| `potion_felix1.txt` / `potion_felix2.txt` | Archivos de prueba para el ejercicio 3 |

## Ejercicios

### Ejercicio 1 — Cifrado AES en modo CBC

Cifra y descifra el mensaje `Expecto Patronum` con AES-256 en modo CBC, usando una clave de 32 bytes y un IV aleatorio. Aplica padding PKCS7 y muestra texto plano, clave, IV, criptograma en hexadecimal y texto descifrado.

```bash
python3 ej1.py
```

**Conceptos:** cifrado simétrico, AES, modo CBC, IV, padding PKCS7.

---

### Ejercicio 2 — Comparación de modos de operación en AES

Cifra el mismo mensaje con la misma clave en cuatro modos: **CBC**, **OFB**, **CFB** y **ECB**. Utiliza un IV distinto por modo cuando corresponde (ECB no usa IV) y compara los criptogramas resultantes.

```bash
python3 ej2.py
```

**Conceptos:** modos de bloque vs modos de flujo, padding, papel del IV, debilidades de ECB (bloques repetidos).

---

### Ejercicio 3 — Función hash de archivos e integridad

Calcula el hash **MD5** de dos archivos de texto y los compara con un hash de referencia para detectar cuál conserva el contenido original.

```bash
python3 ej3.py
```

**Conceptos:** integridad de datos, huella digital, efecto avalancha, limitaciones de MD5 en contextos criptográficos.

---

### Ejercicio 4 — Verificación de integridad con SHA-256

Calcula el hash **SHA-256** de un texto original y de varias variantes mínimas (punto final, mayúsculas, cambio de palabra). Compara visualmente los resultados e incluye un modo interactivo para hashear texto ingresado por teclado.

```bash
python3 ej4.py
```

**Conceptos:** SHA-256, efecto avalancha, sensibilidad del hash a cambios mínimos.

---

### Ejercicio 5 — Mini laboratorio de cifrado clásico (César)

Implementa el cifrado César sobre el alfabeto inglés (sin distinguir mayúsculas/minúsculas). Permite cifrar y descifrar con desplazamiento elegido, y realiza fuerza bruta sobre el texto `VOGVCCZRIDLJ`.

```bash
python3 ej5.py
```

**Conceptos:** cifrado clásico, fuerza bruta, espacio de claves reducido, análisis de frecuencias.

---

## Panorama general

Los ejercicios recorren tres áreas fundamentales de la seguridad informática:

1. **Confidencialidad** (ejercicios 1, 2 y 5): proteger el contenido mediante cifrado simétrico moderno y clásico.
2. **Integridad** (ejercicios 3 y 4): verificar que los datos no fueron alterados mediante funciones hash.
3. **Análisis de debilidades** (ejercicios 2 y 5): comparar modos de cifrado, entender por qué ECB y César son inseguros, y experimentar con ataques sencillos.

## Notas

- Los IV generados con `os.urandom()` cambian en cada ejecución; los criptogramas de los ejercicios 1 y 2 serán distintos cada vez que se corran.
- En el ejercicio 2, los modos OFB y CFB se importan desde `cryptography.hazmat.decrepit.ciphers.modes` por compatibilidad con versiones recientes de la librería.
- Los ejercicios tienen fines **educativos**; no deben usarse como implementación de seguridad en producción.

## Autor

Trabajos prácticos — Auditoría y Seguridad Informática.
