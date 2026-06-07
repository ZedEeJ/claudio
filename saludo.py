def saludar(nombre):
    """Devuelve un saludo personalizado."""
    return f"Hola, {nombre}! Bienvenido."


def despedir(nombre):
    """Devuelve una despedida personalizada."""
    return f"Hasta luego, {nombre}!"

if __name__ == "__main__":
    print(saludar("Mundo"))
    print(despedir("Mundo"))
