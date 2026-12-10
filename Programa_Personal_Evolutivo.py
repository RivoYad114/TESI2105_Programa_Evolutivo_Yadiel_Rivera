# Programa_Personal_Evolutivo.py
from empleado import Empleado, TARIFA_MINIMA
from registro_semanal import RegistroSemanal, DIAS_SEMANA


def mostrar_resultados(empleado, registro, pago_total, pago_extra, mensaje_tiempo):
    diferencia_tarifa_minima = empleado.pago_por_hora - TARIFA_MINIMA
    print("\n----- REGISTRO DE HORAS DE TRABAJO -----")
    print("Empleado:", empleado.nombre)
    print("Total de horas trabajadas en la semana:", registro.total_horas())
    print("Pago por hora: $" + str(empleado.pago_por_hora))
    print(mensaje_tiempo)
    print("Pago por horas extra: $" + str(pago_extra))
    print("Pago total de la semana: $" + str(pago_total))
    print("Diferencia respecto a la tarifa minima ($" + str(TARIFA_MINIMA) + "): $" + str(diferencia_tarifa_minima))


def main():
    # 1. Crear el objeto Empleado
    nombre = input("Nombre del empleado: ")
    pago_por_hora = float(input("Pago por hora ($): "))
    empleado = Empleado(nombre, pago_por_hora)

    # 2. Crear el objeto RegistroSemanal y llenarlo
    registro = RegistroSemanal()
    for dia in DIAS_SEMANA:
        horas = float(input("Horas trabajadas el " + dia + ": "))
        registro.agregar_horas(horas)

    registro.mostrar()

    # 3. Corrección opcional (ya no es automática)
    respuesta = input("\n¿Deseas corregir las horas de algún día? (s/n): ")
    if respuesta.lower() == "s":
        indice = int(input("Número del día (0=Lunes ... 4=Viernes): "))
        horas_nuevas = float(input("Horas corregidas: "))
        registro.corregir_dia(indice, horas_nuevas)
        registro.mostrar()

    # 4. Calcular y mostrar el pago
    pago_total, pago_extra, mensaje_tiempo = empleado.calcular_pago(registro.total_horas())
    pago_total = round(pago_total, 2)
    mostrar_resultados(empleado, registro, pago_total, pago_extra, mensaje_tiempo)


if __name__ == "__main__":
    main()