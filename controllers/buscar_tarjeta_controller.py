from models.buscar_tarjeta_model import BuscarTarjetaModel


class BuscarTarjetaController:
    def __init__(self, vista=None, modelo=None):
        self.vista = vista
        self.modelo = modelo if modelo is not None else BuscarTarjetaModel()

    def realizar_busqueda(self, texto: str = "", rareza: str = "Todas"):
        texto_limpio = (texto or "").strip()
        rareza_limpia = (rareza or "Todas").strip()
        return self.modelo.buscar_tarjetas(texto_limpio, rareza_limpia)

    def actualizar_tarjeta(self, id_tarjeta: int, datos_raw: dict):
        if not id_tarjeta:
            return False, "ID de carta no válido."

        nombre = (datos_raw.get("nombre") or "").strip()
        tipo = (datos_raw.get("tipo") or "").strip()
        rareza = (datos_raw.get("rareza") or "").strip()

        if not nombre or not tipo or not rareza:
            return False, "Por favor completa los campos obligatorios: Nombre, Tipo y Rareza."

        imagen_raw = (datos_raw.get("imagen") or "").strip()
        descripcion_raw = (datos_raw.get("descripcion") or "").strip()

        datos_limpios = {
            "nombre": nombre,
            "tipo": tipo,
            "rareza": rareza,
            "vida": int(datos_raw.get("vida", 0)),
            "ataque": int(datos_raw.get("ataque", 0)),
            "defensa": int(datos_raw.get("defensa", 0)),
            "precio": round(float(datos_raw.get("precio", 0.0)), 2),
            "fecha_registro": datos_raw.get("fecha_registro"),
            "imagen": imagen_raw or None,
            "descripcion": descripcion_raw or None,
        }

        return self.modelo.actualizar_tarjeta(id_tarjeta, datos_limpios)

    def eliminar_tarjeta(self, id_tarjeta: int):
        if not id_tarjeta:
            return False, "ID de carta no válido."
        return self.modelo.eliminar_tarjeta(id_tarjeta)