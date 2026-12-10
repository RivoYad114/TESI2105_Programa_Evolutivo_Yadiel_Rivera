# archivos.py
from registro_semanal import DIAS_SEMANA

NOMBRE_ARCHIVO = "resumen_semanal.txt"


def guardar_resumen(empleado, registro, pago_total, pago_extra, mensaje_tiempo):
    """Guarda el resumen semanal en un archivo de texto.
    Retorna True si se guardó y False si hubo un error."""
    try:
        with open(NOMBRE_ARCHIVO, "w", encoding="utf-8") as archivo:
            archivo.write("----- RESUMEN SEMANAL -----\n")
            archivo.write("Empleado: " + empleado.nombre + "\n")
            archivo.write("Pago por hora: $" + str(empleado.pago_por_hora) + "\n")

            # TAREA 1: una línea por día
            archivo.write("\nHoras por día:\n")
            horas = registro.horas_por_dia
            for i in range(len(horas)):
                archivo.write(DIAS_SEMANA[i] + ": " + str(horas[i]) + " horas\n")

            # TAREA 2: totales y pago
            archivo.write("\nTotal de horas: " + str(registro.total_horas()) + "\n")
            archivo.write(mensaje_tiempo + "\n")
            archivo.write("Pago por horas extra: $" + str(pago_extra) + "\n")
            archivo.write("Pago total de la semana: $" + str(pago_total) + "\n")

        return True
    except OSError as error:
        print("Error: no se pudo guardar el archivo:", error)
        return False