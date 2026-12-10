# Programa_Personal_Evolutivo.py
from empleado import Empleado, TARIFA_MINIMA
from registro_semanal import RegistroSemanal, DIAS_SEMANA
from validaciones import pedir_texto, pedir_decimal, pedir_entero, pedir_si_no 
from empleado import EmpleadoRegular, EmpleadoPorContrato, TARIFA_MINIMA
from archivos import guardar_resumen, NOMBRE_ARCHIVO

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
    # 1. Crear el Empleado (se repite si el setter rechaza los datos)
    tipo = pedir_entero("Tipo de empleado (1=Regular, 2=Por contrato): ", 1, 2)
    while True:
        nombre = pedir_texto("Nombre del empleado: ")
        pago_por_hora = pedir_decimal("Pago por hora ($): ", 0)
        try:
            if tipo == 1:
                empleado = EmpleadoRegular(nombre, pago_por_hora)
            else:
                empleado = EmpleadoPorContrato(nombre, pago_por_hora)
            break
        except ValueError as error:
            print("Error:", error)

    # 2. Crear el RegistroSemanal y llenarlo
    registro = RegistroSemanal()
    for dia in DIAS_SEMANA:
        horas = pedir_decimal("Horas trabajadas el " + dia + ": ", 0, 24)
        registro.agregar_horas(horas)

    registro.mostrar()

    # 3. Corrección opcional
    if pedir_si_no("\n¿Deseas corregir las horas de algún día? (s/n): "):
        indice = pedir_entero("Número del día (0=Lunes ... 4=Viernes): ", 0, 4)
        horas_nuevas = pedir_decimal("Horas corregidas: ", 0, 24)
        registro.corregir_dia(indice, horas_nuevas)
        registro.mostrar()

    # 4. Calcular y mostrar el pago
    pago_total, pago_extra, mensaje_tiempo = empleado.calcular_pago(registro.total_horas())
    pago_total = round(pago_total, 2)
    mostrar_resultados(empleado, registro, pago_total, pago_extra, mensaje_tiempo)

    if pedir_si_no("\n¿Deseas guardar el resumen en un archivo? (s/n): "):
        if guardar_resumen(empleado, registro, pago_total, pago_extra, mensaje_tiempo):
            print("Resumen guardado en " + NOMBRE_ARCHIVO)
    
if __name__ == "__main__":
    main()