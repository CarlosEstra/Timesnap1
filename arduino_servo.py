"""Comunicación serial de TimeSnap con tres servomotores SG90."""

import os
import time
import unicodedata


ARDUINO_BAUDRATE = 9600


def normalizar_puesto(puesto):
    texto = unicodedata.normalize("NFKD", str(puesto or ""))
    texto = "".join(caracter for caracter in texto if not unicodedata.combining(caracter))
    texto = texto.upper().strip()

    # Barrendero e intendente representan el mismo servo en este prototipo.
    if texto in {"BARRENDERO", "INTENDENTE", "LIMPIEZA"}:
        return "BARRENDERO"
    if texto in {"BODEGA", "ALMACEN", "ALMACENISTA"}:
        return "BODEGA"
    if texto in {"ADMINISTRADOR", "ADMIN", "ADMINISTRATIVO"}:
        return "ADMINISTRADOR"
    return texto


def obtener_puerto_arduino():
    configurado = os.getenv("TIMESNAP_ARDUINO_PORT")
    if configurado:
        return configurado

    try:
        from serial.tools import list_ports

        for puerto in list_ports.comports():
            descripcion = f"{puerto.description} {puerto.manufacturer}".upper()
            if any(nombre in descripcion for nombre in ("ARDUINO", "CH340", "USB-SERIAL", "USB SERIAL")):
                return puerto.device
    except Exception:
        pass

    return "COM3"


def activar_servo(tipo, puesto):
    puesto_normalizado = normalizar_puesto(puesto)
    if puesto_normalizado not in {"BARRENDERO", "BODEGA", "ADMINISTRADOR"}:
        return {
            "success": False,
            "message": f"No hay un servo configurado para el puesto '{puesto}'.",
            "puesto": puesto,
        }

    comando = f"{str(tipo).strip().upper()}:{puesto_normalizado}\n"
    puerto = obtener_puerto_arduino()

    try:
        import serial

        with serial.Serial(puerto, ARDUINO_BAUDRATE, timeout=2) as arduino:
            # El UNO suele reiniciarse al abrir el puerto USB.
            time.sleep(2)
            arduino.write(comando.encode("ascii"))
            arduino.flush()

        print(f"✅ Arduino: {comando.strip()} enviado por {puerto}")
        return {
            "success": True,
            "port": puerto,
            "command": comando.strip(),
            "puesto": puesto_normalizado,
        }
    except ImportError:
        mensaje = "Falta instalar pyserial: pip install pyserial"
    except Exception as error:
        mensaje = f"No se pudo activar el servo en {puerto}: {error}"

    print(f"⚠️ Arduino: {mensaje}")
    return {"success": False, "port": puerto, "message": mensaje, "puesto": puesto_normalizado}
