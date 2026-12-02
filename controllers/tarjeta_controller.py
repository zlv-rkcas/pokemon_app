from models.tarjeta_model import TarjetaModel


class TarjetaController:
    def __init__(self, vista=None, modelo=None):
        self.vista = vista
        self.modelo = modelo if modelo is not None else TarjetaModel()

    def procesar_registro(self, datos_raw: dict):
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

        return self.modelo.guardar_tarjeta(datos_limpios)