from pathlib import Path
from PyQt5.QtCore import QByteArray, QDateTime, Qt, QUrl, pyqtSignal
from PyQt5.QtGui import QPixmap
from PyQt5.QtNetwork import QNetworkAccessManager, QNetworkReply, QNetworkRequest
from PyQt5.QtWidgets import (
    QComboBox,
    QDateTimeEdit,
    QDialog,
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

ESTILO_CARTAS_QSS = """
QScrollArea#scrollCartas {
    border: none;
    background-color: transparent;
}

QWidget#contenedorCartas {
    background-color: transparent;
}

QFrame#cartaItem {
    background-color: rgba(15, 23, 42, 0.85);
    border: 1px solid rgba(148, 163, 184, 0.25);
    border-radius: 14px;
}

QFrame#cartaItem:hover {
    border: 2px solid #818cf8;
    background-color: rgba(30, 41, 59, 0.95);
}

QFrame#cartaGrande {
    background-color: #1e293b;
    border: 2px solid #6366f1;
    border-radius: 18px;
}

QLabel#cartaImagen {
    background-color: rgba(30, 41, 59, 0.9);
    border: 1px solid rgba(148, 163, 184, 0.2);
    border-radius: 10px;
    color: #94a3b8;
    font-size: 12px;
}

QLabel#cartaImagenGrande {
    background-color: rgba(15, 23, 42, 0.85);
    border: 1px solid rgba(148, 163, 184, 0.25);
    border-radius: 14px;
    color: #94a3b8;
    font-size: 14px;
}

QLabel#cartaNombre {
    font-size: 16px;
    font-weight: 700;
    color: #f8fafc;
    background: transparent;
}

QLabel#cartaNombreGrande {
    font-size: 24px;
    font-weight: 700;
    color: #f8fafc;
    background: transparent;
}

QLabel#cartaBadge {
    background-color: rgba(99, 102, 241, 0.22);
    color: #a5b4fc;
    border: 1px solid rgba(129, 140, 248, 0.4);
    border-radius: 6px;
    padding: 3px 9px;
    font-size: 12px;
    font-weight: 600;
}

QLabel#cartaPrecio {
    font-size: 15px;
    font-weight: 700;
    color: #34d399;
    background: transparent;
}

QLabel#cartaPrecioGrande {
    font-size: 20px;
    font-weight: 700;
    color: #34d399;
    background: transparent;
}

QFrame#statBox {
    background-color: rgba(30, 41, 59, 0.75);
    border: 1px solid rgba(148, 163, 184, 0.15);
    border-radius: 8px;
}

QPushButton#btnSecundario {
    background-color: #334155;
    color: #f8fafc;
    border: none;
    border-radius: 10px;
    padding: 10px 14px;
    font-weight: 600;
}

QPushButton#btnSecundario:hover {
    background-color: #475569;
}

QPushButton#btnEliminar {
    background-color: #dc2626;
    color: #ffffff;
    border: none;
    border-radius: 10px;
    padding: 10px 14px;
    font-weight: 700;
}

QPushButton#btnEliminar:hover {
    background-color: #b91c1c;
}
"""


class DialogoEditarCarta(QDialog):
    def __init__(self, registro: dict, parent=None):
        super().__init__(parent)
        self.datos_guardados = None
        self.setWindowTitle(f"Editar Carta #{registro.get('id', '')}")
        self.resize(620, 680)
        self.setModal(True)
        self._construir_ui(registro)

    def _construir_ui(self, reg: dict):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(12)

        lbl_tit = QLabel("Modificar Carta")
        lbl_tit.setObjectName("titulo")
        lbl_tit.setAlignment(Qt.AlignCenter)
        layout.addWidget(lbl_tit)

        grid = QGridLayout()
        grid.setHorizontalSpacing(12)
        grid.setVerticalSpacing(10)

        self.input_nombre = QLineEdit(str(reg.get("nombre") or ""))
        self.input_nombre.setMaxLength(100)
        grid.addWidget(QLabel("Nombre *"), 0, 0, 1, 2)
        grid.addWidget(self.input_nombre, 1, 0, 1, 2)

        self.input_tipo = QLineEdit(str(reg.get("tipo") or ""))
        self.input_tipo.setMaxLength(50)

        self.combo_rareza = QComboBox()
        rarezas = ["Común", "Poco Común", "Rara", "Épica", "Legendaria", "Mítica"]
        self.combo_rareza.addItems(rarezas)
        rareza_actual = str(reg.get("rareza") or "Común")
        if rareza_actual in rarezas:
            self.combo_rareza.setCurrentText(rareza_actual)

        grid.addWidget(QLabel("Tipo *"), 2, 0)
        grid.addWidget(QLabel("Rareza *"), 2, 1)
        grid.addWidget(self.input_tipo, 3, 0)
        grid.addWidget(self.combo_rareza, 3, 1)

        self.spin_vida = QSpinBox()
        self.spin_vida.setRange(0, 999999999)
        self.spin_vida.setValue(int(reg.get("vida") or 0))

        self.spin_ataque = QSpinBox()
        self.spin_ataque.setRange(0, 999999999)
        self.spin_ataque.setValue(int(reg.get("ataque") or 0))

        self.spin_defensa = QSpinBox()
        self.spin_defensa.setRange(0, 999999999)
        self.spin_defensa.setValue(int(reg.get("defensa") or 0))

        fila_stats = QHBoxLayout()
        for tit, spin in [("HP", self.spin_vida), ("ATK", self.spin_ataque), ("DEF", self.spin_defensa)]:
            col = QVBoxLayout()
            col.addWidget(QLabel(tit))
            col.addWidget(spin)
            fila_stats.addLayout(col)
        grid.addLayout(fila_stats, 4, 0, 1, 2)

        self.spin_precio = QDoubleSpinBox()
        self.spin_precio.setDecimals(2)
        self.spin_precio.setRange(0.0, 99999999.99)
        self.spin_precio.setPrefix("$ ")
        self.spin_precio.setValue(float(reg.get("precio") or 0.0))

        self.dt_fecha = QDateTimeEdit()
        self.dt_fecha.setCalendarPopup(True)
        self.dt_fecha.setDisplayFormat("yyyy-MM-dd HH:mm:ss")
        fecha_str = str(reg.get("fecha_registro") or "")
        dt = QDateTime.fromString(fecha_str, "yyyy-MM-dd HH:mm:ss")
        self.dt_fecha.setDateTime(dt if dt.isValid() else QDateTime.currentDateTime())

        grid.addWidget(QLabel("Precio *"), 5, 0)
        grid.addWidget(QLabel("Fecha de Registro"), 5, 1)
        grid.addWidget(self.spin_precio, 6, 0)
        grid.addWidget(self.dt_fecha, 6, 1)

        self.input_imagen = QLineEdit(str(reg.get("imagen") or ""))
        self.input_imagen.setMaxLength(500)
        grid.addWidget(QLabel("URL de Imagen"), 7, 0, 1, 2)
        grid.addWidget(self.input_imagen, 8, 0, 1, 2)

        self.text_descripcion = QTextEdit()
        self.text_descripcion.setPlainText(str(reg.get("descripcion") or ""))
        grid.addWidget(QLabel("Descripción"), 9, 0, 1, 2)
        grid.addWidget(self.text_descripcion, 10, 0, 1, 2)

        layout.addLayout(grid)

        fila_btns = QHBoxLayout()
        btn_cancelar = QPushButton("Cancelar")
        btn_cancelar.setObjectName("btnSecundario")
        btn_cancelar.setCursor(Qt.PointingHandCursor)
        btn_cancelar.clicked.connect(self.reject)

        btn_guardar = QPushButton("Guardar Cambios")
        btn_guardar.setObjectName("btnGuardar")
        btn_guardar.setCursor(Qt.PointingHandCursor)
        btn_guardar.clicked.connect(self._aceptar)

        fila_btns.addWidget(btn_cancelar)
        fila_btns.addWidget(btn_guardar)
        layout.addLayout(fila_btns)

    def _aceptar(self):
        self.datos_guardados = {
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
        self.accept()


class DialogoCartaAmpliada(QDialog):
    def __init__(self, registro: dict, controller, net_manager: QNetworkAccessManager, parent=None):
        super().__init__(parent)
        self.registro = registro
        self.controller = controller
        self.net_manager = net_manager
        self.pixmap_original = None
        self.hubo_cambios = False
        self.setWindowTitle(f"Carta: {registro.get('nombre') or 'Detalle'}")
        self.resize(640, 780)
        self.setModal(True)
        self._construir_ui(registro)

        url_img = (registro.get("imagen") or "").strip()
        if url_img:
            self._cargar_imagen_grande(url_img)

    def _construir_ui(self, reg: dict):
        layout_externo = QVBoxLayout(self)
        layout_externo.setContentsMargins(16, 16, 16, 16)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("border: none; background: transparent;")

        marco = QFrame()
        marco.setObjectName("cartaGrande")
        layout = QVBoxLayout(marco)
        layout.setContentsMargins(24, 24, 24, 24)
        layout.setSpacing(14)

        fila_top = QHBoxLayout()
        lbl_nombre = QLabel(str(reg.get("nombre") or "Sin nombre"))
        lbl_nombre.setObjectName("cartaNombreGrande")
        lbl_nombre.setWordWrap(True)

        precio_val = float(reg.get("precio") or 0)
        lbl_precio = QLabel(f"${precio_val:.2f}")
        lbl_precio.setObjectName("cartaPrecioGrande")

        fila_top.addWidget(lbl_nombre, stretch=3)
        fila_top.addWidget(lbl_precio, stretch=1, alignment=Qt.AlignRight | Qt.AlignTop)
        layout.addLayout(fila_top)

        fila_meta = QHBoxLayout()
        lbl_tipo = QLabel(f"Tipo: {reg.get('tipo') or 'General'}")
        lbl_tipo.setStyleSheet("color: #e2e8f0; font-size: 14px; font-weight: 600; background: transparent;")

        lbl_rareza = QLabel(str(reg.get("rareza") or "Común"))
        lbl_rareza.setObjectName("cartaBadge")

        fila_meta.addWidget(lbl_tipo)
        fila_meta.addStretch()
        fila_meta.addWidget(lbl_rareza)
        layout.addLayout(fila_meta)

        self.lbl_imagen = QLabel("Sin imagen")
        self.lbl_imagen.setObjectName("cartaImagenGrande")
        self.lbl_imagen.setAlignment(Qt.AlignCenter)
        self.lbl_imagen.setMinimumHeight(290)
        layout.addWidget(self.lbl_imagen)

        fila_stats = QHBoxLayout()
        fila_stats.setSpacing(10)
        for etiqueta, clave in [("HP", "vida"), ("ATK", "ataque"), ("DEF", "defensa")]:
            box = QFrame()
            box.setObjectName("statBox")
            box_lay = QVBoxLayout(box)
            box_lay.setContentsMargins(10, 8, 10, 8)
            box_lay.setSpacing(2)

            lbl_k = QLabel(etiqueta)
            lbl_k.setAlignment(Qt.AlignCenter)
            lbl_k.setStyleSheet("color: #94a3b8; font-size: 11px; font-weight: 700; background: transparent;")

            lbl_v = QLabel(str(reg.get(clave) or 0))
            lbl_v.setAlignment(Qt.AlignCenter)
            lbl_v.setStyleSheet("color: #f8fafc; font-size: 18px; font-weight: 700; background: transparent;")

            box_lay.addWidget(lbl_k)
            box_lay.addWidget(lbl_v)
            fila_stats.addWidget(box)
        layout.addLayout(fila_stats)

        fecha = reg.get("fecha_registro") or "No registrada"
        url_img = reg.get("imagen") or "Sin URL de imagen"
        lbl_extra = QLabel(f"Fecha de registro: {fecha}\nImagen: {url_img}")
        lbl_extra.setWordWrap(True)
        lbl_extra.setStyleSheet("color: #94a3b8; font-size: 12px; background: transparent;")
        layout.addWidget(lbl_extra)

        lbl_desc_tit = QLabel("Descripción")
        lbl_desc_tit.setStyleSheet("color: #cbd5e1; font-size: 14px; font-weight: 600; background: transparent;")
        layout.addWidget(lbl_desc_tit)

        txt_desc = QTextEdit()
        txt_desc.setReadOnly(True)
        txt_desc.setMinimumHeight(100)
        txt_desc.setPlainText(str(reg.get("descripcion") or "Sin descripción."))
        layout.addWidget(txt_desc)

        # Acciones: Editar, Eliminar y Cerrar
        fila_acciones = QHBoxLayout()
        fila_acciones.setSpacing(10)

        btn_editar = QPushButton("Editar")
        btn_editar.setObjectName("btnSecundario")
        btn_editar.setCursor(Qt.PointingHandCursor)
        btn_editar.clicked.connect(self._editar)

        btn_eliminar = QPushButton("Eliminar")
        btn_eliminar.setObjectName("btnEliminar")
        btn_eliminar.setCursor(Qt.PointingHandCursor)
        btn_eliminar.clicked.connect(self._eliminar)

        btn_cerrar = QPushButton("Cerrar")
        btn_cerrar.setObjectName("btnGuardar")
        btn_cerrar.setCursor(Qt.PointingHandCursor)
        btn_cerrar.clicked.connect(self.accept)

        fila_acciones.addWidget(btn_editar)
        fila_acciones.addWidget(btn_eliminar)
        fila_acciones.addWidget(btn_cerrar)
        layout.addLayout(fila_acciones)

        scroll.setWidget(marco)
        layout_externo.addWidget(scroll)

    def _editar(self):
        if self.controller is None:
            QMessageBox.critical(self, "Error", "No hay controlador conectado.")
            return

        dlg = DialogoEditarCarta(self.registro, self)
        dlg.setStyleSheet(self.styleSheet())
        if dlg.exec_() == QDialog.Accepted and dlg.datos_guardados:
            id_carta = self.registro.get("id")
            ok, msg = self.controller.actualizar_tarjeta(id_carta, dlg.datos_guardados)
            if ok:
                QMessageBox.information(self, "Actualizado", msg)
                self.hubo_cambios = True
                self.accept()
            else:
                QMessageBox.warning(self, "Error", msg)

    def _eliminar(self):
        if self.controller is None:
            QMessageBox.critical(self, "Error", "No hay controlador conectado.")
            return

        nombre = self.registro.get("nombre") or "esta carta"
        resp = QMessageBox.question(
            self,
            "Confirmar eliminación",
            f"¿Seguro que deseas eliminar '{nombre}'?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No,
        )
        if resp == QMessageBox.Yes:
            id_carta = self.registro.get("id")
            ok, msg = self.controller.eliminar_tarjeta(id_carta)
            if ok:
                QMessageBox.information(self, "Eliminado", msg)
                self.hubo_cambios = True
                self.accept()
            else:
                QMessageBox.warning(self, "Error", msg)

    def _cargar_imagen_grande(self, url_str: str):
        url = QUrl(url_str)
        if not url.isValid() or url.scheme() not in ("http", "https"):
            self.lbl_imagen.setText("URL inválida")
            return

        self.lbl_imagen.setText("Cargando imagen ampliada...")
        peticion = QNetworkRequest(url)
        respuesta = self.net_manager.get(peticion)
        respuesta.finished.connect(lambda rep=respuesta: self._on_imagen_cargada(rep))

    def _on_imagen_cargada(self, respuesta: QNetworkReply):
        try:
            if respuesta.error() == QNetworkReply.NoError:
                data: QByteArray = respuesta.readAll()
                pixmap = QPixmap()
                if pixmap.loadFromData(data):
                    self.pixmap_original = pixmap
                    self._aplicar_escala()
                    return
            self.lbl_imagen.setText("No se pudo cargar la imagen")
        finally:
            respuesta.deleteLater()

    def _aplicar_escala(self):
        if self.pixmap_original and not self.pixmap_original.isNull():
            ancho = max(200, self.lbl_imagen.width() - 16)
            alto = max(180, self.lbl_imagen.height() - 16)
            escalada = self.pixmap_original.scaled(
                ancho,
                alto,
                Qt.KeepAspectRatio,
                Qt.SmoothTransformation,
            )
            self.lbl_imagen.setPixmap(escalada)

    def resizeEvent(self, event):
        super().resizeEvent(event)
        self._aplicar_escala()


class TarjetaCardWidget(QFrame):
    seleccionada = pyqtSignal(dict)

    def __init__(self, registro: dict, net_manager: QNetworkAccessManager, parent=None):
        super().__init__(parent)
        self.registro = registro
        self.net_manager = net_manager
        self.setObjectName("cartaItem")
        self.setCursor(Qt.PointingHandCursor)
        self._construir_ui(registro)

        url_img = (registro.get("imagen") or "").strip()
        if url_img:
            self._cargar_imagen_url(url_img)

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.seleccionada.emit(self.registro)
        super().mousePressEvent(event)

    def _construir_ui(self, reg: dict):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(14, 14, 14, 14)
        layout.setSpacing(10)

        self.lbl_imagen = QLabel("Sin imagen")
        self.lbl_imagen.setObjectName("cartaImagen")
        self.lbl_imagen.setAlignment(Qt.AlignCenter)
        self.lbl_imagen.setFixedHeight(155)
        layout.addWidget(self.lbl_imagen)

        fila_titulo = QHBoxLayout()
        lbl_nombre = QLabel(str(reg.get("nombre") or "Sin nombre"))
        lbl_nombre.setObjectName("cartaNombre")
        lbl_nombre.setWordWrap(True)

        precio_val = float(reg.get("precio") or 0)
        lbl_precio = QLabel(f"${precio_val:.2f}")
        lbl_precio.setObjectName("cartaPrecio")

        fila_titulo.addWidget(lbl_nombre, stretch=3)
        fila_titulo.addWidget(lbl_precio, stretch=1, alignment=Qt.AlignRight | Qt.AlignTop)
        layout.addLayout(fila_titulo)

        fila_meta = QHBoxLayout()
        lbl_tipo = QLabel(str(reg.get("tipo") or "General"))
        lbl_tipo.setStyleSheet("color: #cbd5e1; font-size: 12px; background: transparent;")

        lbl_rareza = QLabel(str(reg.get("rareza") or "Común"))
        lbl_rareza.setObjectName("cartaBadge")

        fila_meta.addWidget(lbl_tipo)
        fila_meta.addStretch()
        fila_meta.addWidget(lbl_rareza)
        layout.addLayout(fila_meta)

        fila_stats = QHBoxLayout()
        fila_stats.setSpacing(6)
        for etiqueta, clave in [("HP", "vida"), ("ATK", "ataque"), ("DEF", "defensa")]:
            box = QFrame()
            box.setObjectName("statBox")
            box_lay = QVBoxLayout(box)
            box_lay.setContentsMargins(6, 5, 6, 5)
            box_lay.setSpacing(1)

            lbl_k = QLabel(etiqueta)
            lbl_k.setAlignment(Qt.AlignCenter)
            lbl_k.setStyleSheet("color: #94a3b8; font-size: 10px; font-weight: 700; background: transparent;")

            lbl_v = QLabel(str(reg.get(clave) or 0))
            lbl_v.setAlignment(Qt.AlignCenter)
            lbl_v.setStyleSheet("color: #f8fafc; font-size: 13px; font-weight: 700; background: transparent;")

            box_lay.addWidget(lbl_k)
            box_lay.addWidget(lbl_v)
            fila_stats.addWidget(box)
        layout.addLayout(fila_stats)

        desc = (reg.get("descripcion") or "").strip()
        if desc:
            lbl_desc = QLabel(desc)
            lbl_desc.setWordWrap(True)
            lbl_desc.setStyleSheet("color: #94a3b8; font-size: 12px; background: transparent;")
            layout.addWidget(lbl_desc)

        lbl_hint = QLabel("Clic para ampliar")
        lbl_hint.setAlignment(Qt.AlignRight)
        lbl_hint.setStyleSheet("color: #818cf8; font-size: 11px; font-weight: 600; background: transparent;")
        layout.addWidget(lbl_hint)

        layout.addStretch()

    def _cargar_imagen_url(self, url_str: str):
        url = QUrl(url_str)
        if not url.isValid() or url.scheme() not in ("http", "https"):
            self.lbl_imagen.setText("URL inválida")
            return

        self.lbl_imagen.setText("Cargando imagen...")
        peticion = QNetworkRequest(url)
        respuesta = self.net_manager.get(peticion)
        respuesta.finished.connect(lambda rep=respuesta: self._on_imagen_cargada(rep))

    def _on_imagen_cargada(self, respuesta: QNetworkReply):
        try:
            if respuesta.error() == QNetworkReply.NoError:
                data: QByteArray = respuesta.readAll()
                pixmap = QPixmap()
                if pixmap.loadFromData(data):
                    escalada = pixmap.scaled(
                        self.lbl_imagen.width() - 8,
                        self.lbl_imagen.height() - 8,
                        Qt.KeepAspectRatio,
                        Qt.SmoothTransformation,
                    )
                    self.lbl_imagen.setPixmap(escalada)
                    return
            self.lbl_imagen.setText("No se pudo cargar imagen")
        finally:
            respuesta.deleteLater()


class VentanaBuscarCarta(QWidget):
    volver_registro = pyqtSignal()

    def __init__(self, controller=None):
        super().__init__()
        self.controller = controller
        self.net_manager = QNetworkAccessManager(self)
        self.setWindowTitle("Buscar Cartas / Ítems")
        self.resize(1040, 720)
        self._cargar_estilos()
        self._construir_ui()

    def set_controller(self, controller):
        self.controller = controller

    def _cargar_estilos(self):
        ruta_qss = Path(__file__).resolve().parent.parent / "assets" / "estilos.qss"
        base_qss = ruta_qss.read_text(encoding="utf-8") if ruta_qss.exists() else ""
        self.setStyleSheet(base_qss + "\n" + ESTILO_CARTAS_QSS)

    def _construir_ui(self):
        layout_principal = QVBoxLayout(self)
        layout_principal.setContentsMargins(18, 18, 18, 18)
        layout_principal.setSpacing(14)

        tarjeta = QFrame()
        tarjeta.setObjectName("tarjetaPrincipal")
        layout_tarjeta = QVBoxLayout(tarjeta)
        layout_tarjeta.setContentsMargins(24, 24, 24, 24)
        layout_tarjeta.setSpacing(14)

        barra_top = QHBoxLayout()
        self.btn_ir_registro = QPushButton("← Registrar Carta")
        self.btn_ir_registro.setObjectName("btnSecundario")
        self.btn_ir_registro.setCursor(Qt.PointingHandCursor)
        self.btn_ir_registro.clicked.connect(self.volver_registro.emit)
        barra_top.addWidget(self.btn_ir_registro)
        barra_top.addStretch()
        layout_tarjeta.addLayout(barra_top)

        lbl_titulo = QLabel("Catálogo de Cartas")
        lbl_titulo.setObjectName("titulo")
        lbl_titulo.setAlignment(Qt.AlignCenter)

        lbl_subtitulo = QLabel("Selecciona una carta para ampliarla, editarla o eliminarla")
        lbl_subtitulo.setObjectName("subtitulo")
        lbl_subtitulo.setAlignment(Qt.AlignCenter)

        layout_tarjeta.addWidget(lbl_titulo)
        layout_tarjeta.addWidget(lbl_subtitulo)

        fila_filtros = QHBoxLayout()
        fila_filtros.setSpacing(10)

        self.input_buscar = QLineEdit()
        self.input_buscar.setPlaceholderText("Buscar por nombre o tipo (ej. Dragón, Fuego)...")
        self.input_buscar.returnPressed.connect(self.buscar)

        self.combo_rareza = QComboBox()
        self.combo_rareza.addItems([
            "Todas",
            "Común",
            "Poco Común",
            "Rara",
            "Épica",
            "Legendaria",
            "Mítica",
        ])
        self.combo_rareza.currentIndexChanged.connect(self.buscar)

        self.btn_buscar = QPushButton("Buscar")
        self.btn_buscar.setObjectName("btnGuardar")
        self.btn_buscar.setCursor(Qt.PointingHandCursor)
        self.btn_buscar.clicked.connect(self.buscar)

        self.btn_limpiar = QPushButton("Limpiar")
        self.btn_limpiar.setObjectName("btnSecundario")
        self.btn_limpiar.setCursor(Qt.PointingHandCursor)
        self.btn_limpiar.clicked.connect(self._limpiar_filtros)

        fila_filtros.addWidget(self.input_buscar, stretch=3)
        fila_filtros.addWidget(self.combo_rareza, stretch=1)
        fila_filtros.addWidget(self.btn_buscar)
        fila_filtros.addWidget(self.btn_limpiar)

        layout_tarjeta.addLayout(fila_filtros)

        self.lbl_contador = QLabel("Cartas encontradas: 0")
        self.lbl_contador.setStyleSheet("color: #94a3b8; font-size: 13px; background: transparent;")
        layout_tarjeta.addWidget(self.lbl_contador)

        self.scroll = QScrollArea()
        self.scroll.setObjectName("scrollCartas")
        self.scroll.setWidgetResizable(True)

        self.contenedor_cartas = QWidget()
        self.contenedor_cartas.setObjectName("contenedorCartas")
        self.grid_cartas = QGridLayout(self.contenedor_cartas)
        self.grid_cartas.setSpacing(14)

        self.scroll.setWidget(self.contenedor_cartas)
        layout_tarjeta.addWidget(self.scroll, stretch=1)

        layout_principal.addWidget(tarjeta)

    def _limpiar_filtros(self):
        self.input_buscar.clear()
        self.combo_rareza.setCurrentIndex(0)
        self.buscar()

    def buscar(self):
        if self.controller is None:
            QMessageBox.critical(self, "Error", "No hay un controlador de búsqueda conectado.")
            return

        ok, filas, error = self.controller.realizar_busqueda(
            self.input_buscar.text(),
            self.combo_rareza.currentText(),
        )
        if not ok:
            QMessageBox.critical(self, "Error", error)
            return

        self._renderizar_cartas(filas)

    def _limpiar_grid(self):
        while self.grid_cartas.count():
            item = self.grid_cartas.takeAt(0)
            widget = item.widget()
            if widget is not None:
                widget.deleteLater()

    def _abrir_carta_ampliada(self, registro: dict):
        dialogo = DialogoCartaAmpliada(registro, self.controller, self.net_manager, self)
        dialogo.setStyleSheet(self.styleSheet())
        dialogo.exec_()
        if dialogo.hubo_cambios:
            self.buscar()

    def _renderizar_cartas(self, filas):
        self._limpiar_grid()
        self.lbl_contador.setText(f"Cartas encontradas: {len(filas)}")

        if not filas:
            vacio = QLabel("No se encontraron cartas con esos filtros.")
            vacio.setAlignment(Qt.AlignCenter)
            vacio.setStyleSheet("color: #94a3b8; font-size: 14px; padding: 30px;")
            self.grid_cartas.addWidget(vacio, 0, 0)
            return

        columnas = 3
        for idx, reg in enumerate(filas):
            fila_idx = idx // columnas
            col_idx = idx % columnas
            card = TarjetaCardWidget(reg, self.net_manager)
            card.seleccionada.connect(self._abrir_carta_ampliada)
            self.grid_cartas.addWidget(card, fila_idx, col_idx)