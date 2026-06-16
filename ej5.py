import string

# =====================================================================
# CONFIGURACIÓN
# =====================================================================
ALFABETO = string.ascii_uppercase
TAMANO_ALFABETO = len(ALFABETO)

TEXTO_CIFRADO_EJEMPLO = "VOGVCCZRIDLJ"
MENSAJE_LEGIBLE = "EXPELLIARMUS"


# =====================================================================
# FUNCIONES DE CIFRADO CÉSAR
# =====================================================================
def cesar_transformar(texto: str, desplazamiento: int, cifrar: bool = True) -> str:
    """
    Aplica el cifrado o descifrado César sobre letras del alfabeto inglés.
    No distingue mayúsculas/minúsculas: la salida usa mayúsculas.
    Los caracteres que no son letras se conservan sin cambios.
    """
    desplazamiento = desplazamiento % TAMANO_ALFABETO
    if not cifrar:
        desplazamiento = -desplazamiento

    resultado = []
    for caracter in texto:
        if caracter.isalpha():
            indice = ALFABETO.index(caracter.upper())
            nuevo_indice = (indice + desplazamiento) % TAMANO_ALFABETO
            resultado.append(ALFABETO[nuevo_indice])
        else:
            resultado.append(caracter)
    return "".join(resultado)


def cesar_cifrar(texto: str, desplazamiento: int) -> str:
    return cesar_transformar(texto, desplazamiento, cifrar=True)


def cesar_descifrar(texto: str, desplazamiento: int) -> str:
    return cesar_transformar(texto, desplazamiento, cifrar=False)


def fuerza_bruta(texto_cifrado: str) -> list[tuple[int, str]]:
    """Prueba desplazamientos del 1 al 25 y devuelve (shift, texto)."""
    return [
        (desplazamiento, cesar_descifrar(texto_cifrado, desplazamiento))
        for desplazamiento in range(1, 26)
    ]


# =====================================================================
# ATAQUE DE FUERZA BRUTA SOBRE EL TEXTO DEL ENUNCIADO
# =====================================================================
def demo_fuerza_bruta() -> None:
    print("\n" + "=" * 60)
    print("Fuerza bruta sobre el texto cifrado")
    print("=" * 60)
    print(f"Texto cifrado: {TEXTO_CIFRADO_EJEMPLO}\n")

    resultados = fuerza_bruta(TEXTO_CIFRADO_EJEMPLO)

    print(f"{'Shift':<6} {'Resultado'}")
    print("-" * 40)
    for desplazamiento, descifrado in resultados:
        marca = "  ← mensaje legible" if descifrado == MENSAJE_LEGIBLE else ""
        print(f"{desplazamiento:<6} {descifrado}{marca}")

    for desplazamiento, descifrado in resultados:
        if descifrado == MENSAJE_LEGIBLE:
            print(
                f"\nMensaje legible: desplazamiento {desplazamiento} → {descifrado}"
            )
            break

# =====================================================================
# MENÚ INTERACTIVO
# =====================================================================
def menu_interactivo() -> None:
    print("\n" + "=" * 60)
    print("CIFRADO CÉSAR - Menú interactivo")
    print("=" * 60)
    print("1. Cifrar texto")
    print("2. Descifrar texto")
    print("3. Salir")

    while True:
        print()
        opcion = input("Elegí una opción (1-3): ").strip()

        if opcion == "3":
            print("Fin del programa.")
            break

        if opcion not in {"1", "2"}:
            print("Opción no válida.")
            continue

        texto = input("Ingresá el texto: ")
        try:
            desplazamiento = int(input("Ingresá el desplazamiento (1-25): "))
            if not 1 <= desplazamiento <= 25:
                raise ValueError
        except ValueError:
            print("Desplazamiento inválido. Debe ser un entero entre 1 y 25.")
            continue

        if opcion == "1":
            resultado = cesar_cifrar(texto, desplazamiento)
            print(f"\nTexto cifrado: {resultado}")
        else:
            resultado = cesar_descifrar(texto, desplazamiento)
            print(f"\nTexto descifrado: {resultado}")


# =====================================================================
# PROGRAMA PRINCIPAL
# =====================================================================
if __name__ == "__main__":
    print("=" * 60)
    print("EJERCICIO 5 - Mini laboratorio de cifrado clásico con Python")
    print("=" * 60)

    demo_fuerza_bruta()
    menu_interactivo()
