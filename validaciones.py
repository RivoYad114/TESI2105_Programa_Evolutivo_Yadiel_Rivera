# validaciones.py


def pedir_texto(mensaje):
    # Pide un texto y repite hasta que no esté vacío.
    while True:
        texto = input(mensaje).strip()
        if texto:
            return texto
        print("Error: no puede estar vacío.")


def pedir_decimal(mensaje, minimo, maximo=float("inf")):
    # Pide un número decimal dentro de un rango y repite hasta que sea válido.
    while True:
        try:
            valor = float(input(mensaje))
            if not (minimo <= valor <= maximo):
                print("Error: el valor debe estar entre", minimo, "y", maximo)
            else:
                return valor
        except ValueError:
            print("Error: escribe un número válido (ejemplo: 12.50).")


def pedir_entero(mensaje, minimo, maximo):
    #Pide un número entero dentro de un rango y repite hasta que sea válido.
    while True:
        try:
            valor = int(input(mensaje))
            if not (minimo <= valor <= maximo):
              print("Error: el valor debe estar entre", minimo, "y", maximo)
            else:
              return valor
        except ValueError:
           print("Error:escribe un número entero válido (ejemplo: 3).")


def pedir_si_no(mensaje):
    # """Pide una respuesta y repite hasta que sea 's' o 'n'.
    # Retorna True si es 's' y False si es 'n'.
    while True:
        respuesta = input(mensaje).strip().lower()
        if respuesta == "s":
            return True
        elif respuesta == "n":
            return False
        else:
            print("Error: escribe 's' para sí o 'n' para no.")

