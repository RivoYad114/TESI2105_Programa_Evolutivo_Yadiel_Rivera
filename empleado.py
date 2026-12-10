TARIFA_MINIMA = 8.50
HORAS_REGULARES_MAXIMAS = 40
FACTOR_TIEMPO_EXTRA = 1.5


class Empleado:
    def __init__(self, nombre, pago_por_hora):
        self.nombre = nombre                  # pasa por el setter
        self.pago_por_hora = pago_por_hora    # pasa por el setter

    # ---------- nombre ----------
    @property
    def nombre(self):
        return self.__nombre

    @nombre.setter
    def nombre(self, valor):
        if not valor.strip():
            raise ValueError("El nombre no puede estar vacío.")
        self.__nombre = valor.strip()

    # ---------- pago por hora ----------
    @property
    def pago_por_hora(self):
        return self.__pago_por_hora

    @pago_por_hora.setter
    def pago_por_hora(self, valor):
        if valor < TARIFA_MINIMA:
            raise ValueError("El pago por hora no puede ser menor que la tarifa mínima ($" + str(TARIFA_MINIMA) + ").")
        self.__pago_por_hora = valor

        # ---------- pago semanal (versión base) ----------
    def calcular_pago(self, total_horas):
        pago_total = total_horas * self.pago_por_hora
        return pago_total, 0, "Pago a tarifa normal, sin horas extra."

class EmpleadoRegular(Empleado):
    """Paga tiempo y medio después de las 40 horas."""

    def calcular_pago(self, total_horas):
        if total_horas > HORAS_REGULARES_MAXIMAS:
            horas_extra = total_horas - HORAS_REGULARES_MAXIMAS
            pago_extra = horas_extra * self.pago_por_hora * FACTOR_TIEMPO_EXTRA
            pago_total = (HORAS_REGULARES_MAXIMAS * self.pago_por_hora) + pago_extra
            mensaje_tiempo = "Se trabajaron " + str(horas_extra) + " horas extra esta semana."
        elif total_horas == HORAS_REGULARES_MAXIMAS:
            pago_extra = 0
            pago_total = total_horas * self.pago_por_hora
            mensaje_tiempo = "Se completo exactamente la semana regular, sin horas extra."
        else:
            pago_extra = 0
            pago_total = total_horas * self.pago_por_hora
            mensaje_tiempo = "No se alcanzaron las " + str(HORAS_REGULARES_MAXIMAS) + " horas regulares."
        return pago_total, pago_extra, mensaje_tiempo

class EmpleadoPorContrato(Empleado):
    """Paga todas las horas a tarifa normal, sin horas extra."""

    def calcular_pago(self, total_horas):
        pago_total, pago_extra, _ = super().calcular_pago(total_horas)
        return pago_total, pago_extra, "Empleado por contrato: sin pago de horas extra."