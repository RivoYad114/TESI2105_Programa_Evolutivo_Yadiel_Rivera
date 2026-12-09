# registro_semanal.py

DIAS_SEMANA = ["Lunes", "Martes", "Miercoles", "Jueves", "Viernes"]


class RegistroSemanal:
    def __init__(self):
        self.__horas_por_dia = []      # atributo privado: la lista de horas

    @property
    def horas_por_dia(self):
        return list(self.__horas_por_dia)   # devuelve una copia, para proteger la original

    def agregar_horas(self, horas):
        if horas < 0 or horas > 24:
            raise ValueError("Las horas deben estar entre 0 y 24.")
        if len(self.__horas_por_dia) >= len(DIAS_SEMANA):
            raise ValueError("La semana ya tiene todos sus días registrados.")
        self.__horas_por_dia.append(horas)

    def total_horas(self):
        return sum(self.__horas_por_dia)
    

    def corregir_dia(self, indice, horas_corregidas):
        # 1. Validar el índice
        if indice < 0 or indice >= len(self.__horas_por_dia):
            raise ValueError("Ese día no existe en el registro.")
        # 2. Validar las horas
        if horas_corregidas < 0 or horas_corregidas > 24:
            raise ValueError("Las horas deben estar entre 0 y 24.")
        # 3. Modificar el dato (solo si todo está bien)
        self.__horas_por_dia[indice] = horas_corregidas

    def mostrar(self):
        # recorre con for y muestra cada día con sus horas
        print("Horas registradas:")
        for i in range(len(self.__horas_por_dia)):
            print(" -", DIAS_SEMANA[i] + ":", self.__horas_por_dia[i], "horas")
