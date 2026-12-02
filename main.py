import sys
from PyQt5.QtGui import QFont
from PyQt5.QtWidgets import QApplication
from controllers.buscar_tarjeta_controller import BuscarTarjetaController
from controllers.tarjeta_controller import TarjetaController
from models.buscar_tarjeta_model import BuscarTarjetaModel
from models.tarjeta_model import TarjetaModel
from views.buscar_carta import VentanaBuscarCarta
from views.registro_carta import VentanaRegistro


def main():
    app = QApplication(sys.argv)
    app.setFont(QFont("Inter", 10))

    # Registro
    modelo_reg = TarjetaModel()
    vista_reg = VentanaRegistro()
    controlador_reg = TarjetaController(vista=vista_reg, modelo=modelo_reg)
    vista_reg.set_controller(controlador_reg)

    # Búsqueda
    modelo_bus = BuscarTarjetaModel()
    vista_bus = VentanaBuscarCarta()
    controlador_bus = BuscarTarjetaController(vista=vista_bus, modelo=modelo_bus)
    vista_bus.set_controller(controlador_bus)

    def ir_a_buscar():
        vista_bus.buscar()
        vista_reg.hide()
        vista_bus.show()

    def ir_a_registro():
        vista_bus.hide()
        vista_reg.show()

    vista_reg.abrir_busqueda.connect(ir_a_buscar)
    vista_bus.volver_registro.connect(ir_a_registro)

    # Inicia mostrando solo la pantalla de registro
    vista_reg.show()

    sys.exit(app.exec_())


if __name__ == "__main__":
    main()