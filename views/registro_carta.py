from pathlib import Path
from PyQt5.QtCore import QDateTime, Qt, pyqtSignal
from PyQt5.QtWidgets import (
    QComboBox,
    QDateTimeEdit,
    QDoubleSpinBox,
    QFrame,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMessageBox,
    QPushButton,
    QScrollArea,
    QSpinBox,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)


class VentanaRegistro(QWidget):
    abrir_busqueda = pyqtSignal()

    def __init__(self, controller=None):
        super().__init__()
        self.controller = controller
        self.setWindowTitle("Registro de Entidad / Carta")
        self.resize(740, 780)
        self._cargar_estilos()
        self._construir_ui()

    def set_controller(self, controller):
        self.controller = controller

    def _cargar_estilos(self):
        ruta_qss = Path(__file__).resolve().parent.parent / "assets" / "estilos.qss"
        if ruta_qss.exists():
            self.setStyleSheet(ruta_qss.read_text(encoding="utf-8"))

    def _crear_label(self, texto, obligatorio=False):
        fila = QHBoxLayout()
        fila.setContentsMargins(0, 0, 0, 0)
        fila.setSpacing(4)

        lbl = QLabel(texto)
        lbl.setStyleSheet(
            "font-size: 13px; font-weight: 600; color: #cbd5e1; background: transparent;"
        )
        fila.addWidget(lbl)

        if obligatorio:
            req = QLabel("*")
            req.setStyleSheet(
                "color: #ef4444; font-weight: 700; background: transparent;"
            )
            fila.addWidget(req)

        fila.addStretch()
        contenedor = QWidget()
        contenedor.setStyleSheet("background: transparent;")
        contenedor.setLayout(fila)
        return contenedor

    def _construir_ui(self):
        layout_externo = QVBoxLayout(self)
        layout_externo.setContentsMargins(16, 16, 16, 16)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)

        tarjeta = QFrame()
        tarjeta.setObjectName("tarjetaPrincipal")
        layout_tarjeta = QVBoxLayout(tarjeta)
        layout_tarjeta.setContentsMargins(28, 28, 28, 28)
        layout_tarjeta.setSpacing(16)

        lbl_titulo = QLabel("Registro de Ítem / Personaje")
        lbl_titulo.setObjectName("titulo")
        lbl_titulo.setAlignment(Qt.AlignCenter)

        lbl_subtitulo = QLabel(
            "Completa los atributos para almacenar el registro en la base de datos"
        )
        lbl_subtitulo.setObjectName("subtitulo")
        lbl_subtitulo.setAlignment(Qt.AlignCenter)

        layout_tarjeta.addWidget(lbl_titulo)
        layout_tarjeta.addWidget(lbl_subtitulo)

        grid = QGridLayout()
        grid.setHorizontalSpacing(14)
        grid.setVerticalSpacing(12)

        self.input_nombre = QLineEdit()
        self.input_nombre.setMaxLength(100)
        self.input_nombre.setPlaceholderText("Ej. Dragón de Obsidiana")
        grid.addWidget(self._crear_label("Nombre", obligatorio=True), 0, 0, 1, 2)
        grid.addWidget(self.input_nombre, 1, 0, 1, 2)

        self.input_tipo = QLineEdit()
        self.input_tipo.setMaxLength(50)
        self.input_tipo.setPlaceholderText("Ej. Fuego / Bestia")

        self.combo_rareza = QComboBox()
        self.combo_rareza.addItems([
            "Común",
            "Poco Común",
            "Rara",
            "Épica",
            "Legendaria",
            "Mítica",
        ])

        grid.addWidget(self._crear_label("Tipo", obligatorio=True), 2, 0)
        grid.addWidget(self._crear_label("Rareza", obligatorio=True), 2, 1)
        grid.addWidget(self.input_tipo, 3, 0)
        grid.addWidget(self.combo_rareza, 3, 1)

        bloque_stats = QFrame()
        bloque_stats.setObjectName("bloqueStats")
        layout_stats = QGridLayout(bloque_stats)
        layout_stats.setContentsMargins(14, 14, 14, 14)
        layout_stats.setHorizontalSpacing(12)
        layout_stats.setVerticalSpacing(8)

        self.spin_vida = QSpinBox()
        self.spin_vida.setRange(0, 999999999)
        self.spin_vida.setValue(1000)

        self.spin_ataque = QSpinBox()
        self.spin_ataque.setRange(0, 999999999)
        self.spin_ataque.setValue(250)

        self.spin_defensa = QSpinBox()
        self.spin_defensa.setRange(0, 999999999)
        self.spin_defensa.setValue(180)

        layout_stats.addWidget(self._crear_label("Vida (HP)", obligatorio=True), 0, 0)
        layout_stats.addWidget(self._crear_label("Ataque (ATK)", obligatorio=True), 0, 1)
        layout_stats.addWidget(self._crear_label("Defensa (DEF)", obligatorio=True), 0, 2)
        layout_stats.addWidget(self.spin_vida, 1, 0)
        layout_stats.addWidget(self.spin_ataque, 1, 1)
        layout_stats.addWidget(self.spin_defensa, 1, 2)

        grid.addWidget(bloque_stats, 4, 0, 1, 2)

        self.spin_precio = QDoubleSpinBox()
        self.spin_precio.setDecimals(2)
        self.spin_precio.setRange(0.0, 99999999.99)
        self.spin_precio.setPrefix("$ ")

        self.dt_fecha = QDateTimeEdit()
        self.dt_fecha.setCalendarPopup(True)
        self.dt_fecha.setDisplayFormat("yyyy-MM-dd HH:mm:ss")
        self.dt_fecha.setDateTime(QDateTime.currentDateTime())

        grid.addWidget(self._crear_label("Precio ($)", obligatorio=True), 5, 0)
        grid.addWidget(self._crear_label("Fecha de Registro"), 5, 1)
        grid.addWidget(self.spin_precio, 6, 0)
        grid.addWidget(self.dt_fecha, 6, 1)

        self.input_imagen = QLineEdit()
        self.input_imagen.setMaxLength(500)
        self.input_imagen.setPlaceholderText("https://ejemplo.com/recursos/imagen.png")
        grid.addWidget(self._crear_label("URL de Imagen"), 7, 0, 1, 2)
        grid.addWidget(self.input_imagen, 8, 0, 1, 2)

        self.text_descripcion = QTextEdit()
        self.text_descripcion.setPlaceholderText(
            "Escribe las habilidades, historia o detalles adicionales..."
        )
        grid.addWidget(self._crear_label("Descripción"), 9, 0, 1, 2)
        grid.addWidget(self.text_descripcion, 10, 0, 1, 2)

        # Botones: Guardar e Ir a Buscar
        fila_botones = QHBoxLayout()
        fila_botones.setSpacing(10)

        self.btn_guardar = QPushButton("Guardar Registro")
        self.btn_guardar.setObjectName("btnGuardar")
        self.btn_guardar.setCursor(Qt.PointingHandCursor)
        self.btn_guardar.clicked.connect(self._on_guardar_click)

        self.btn_ir_buscar = QPushButton("Buscar Cartas")
        self.btn_ir_buscar.setCursor(Qt.PointingHandCursor)
        self.btn_ir_buscar.setStyleSheet("""
            QPushButton {
                background-color: #334155;
                color: #f8fafc;
                border: none;
                border-radius: 10px;
                padding: 12px 18px;
                font-size: 14px;
                font-weight: 700;
            }
            QPushButton:hover {
                background-color: #475569;
            }
        """)
        self.btn_ir_buscar.clicked.connect(self.abrir_busqueda.emit)

        fila_botones.addWidget(self.btn_guardar, stretch=3)
        fila_botones.addWidget(self.btn_ir_buscar, stretch=1)

        grid.addLayout(fila_botones, 11, 0, 1, 2)

        layout_tarjeta.addLayout(grid)
        scroll.setWidget(tarjeta)
        layout_externo.addWidget(scroll)

    def _limpiar_formulario(self):
        self.input_nombre.clear()
        self.input_tipo.clear()
        self.combo_rareza.setCurrentIndex(0)
        self.spin_vida.setValue(1000)
        self.spin_ataque.setValue(250)
        self.spin_defensa.setValue(180)
        self.spin_precio.setValue(0.0)
        self.dt_fecha.setDateTime(QDateTime.currentDateTime())
        self.input_imagen.clear()
        self.text_descripcion.clear()

    def _on_guardar_click(self):
        if self.controller is None:
            QMessageBox.critical(self, "Error", "No hay un controlador conectado.")
            return

        datos_raw = {
            "nombre": self.input_nombre.text(),
            "tipo": self.input_tipo.text(),
            "rareza": self.combo_rareza.currentText(),
            "vida": self.spin_vida.value(),
            "ataque": self.spin_ataque.value(),
            "defensa": self.spin_defensa.value(),
            "precio": self.spin_precio.value(),
            "fecha_registro": self.dt_fecha.dateTime().toString("yyyy-MM-dd HH:mm:ss"),
            "imagen": self.input_imagen.text(),
            "descripcion": self.text_descripcion.toPlainText(),
        }

        ok, mensaje = self.controller.procesar_registro(datos_raw)
        if ok:
            QMessageBox.information(self, "Éxito", mensaje)
            self._limpiar_formulario()
        else:
            QMessageBox.warning(self, "Atención", mensaje)