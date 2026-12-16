#include <Servo.h>

Servo servoBarrendero;
Servo servoBodega;
Servo servoAdministrador;

const byte PIN_BARRENDERO = 9;
const byte PIN_BODEGA = 10;
const byte PIN_ADMINISTRADOR = 11;

const int POSICION_CERRADA = 0;
const int POSICION_ABIERTA = 90;

void moverServo(Servo &servo) {
  servo.write(POSICION_ABIERTA);
  delay(1000);
  servo.write(POSICION_CERRADA);
}

void procesarComando(String comando) {
  comando.trim();
  comando.toUpperCase();

  int separador = comando.indexOf(':');
  if (separador < 0) {
    Serial.println("ERROR: usa ENTRADA:PUESTO o SALIDA:PUESTO");
    return;
  }

  String puesto = comando.substring(separador + 1);

  if (puesto == "BARRENDERO") {
    moverServo(servoBarrendero);
  } else if (puesto == "BODEGA") {
    moverServo(servoBodega);
  } else if (puesto == "ADMINISTRADOR") {
    moverServo(servoAdministrador);
  } else {
    Serial.print("ERROR: puesto sin servo: ");
    Serial.println(puesto);
    return;
  }

  Serial.print("OK: ");
  Serial.println(comando);
}

void setup() {
  Serial.begin(9600);

  servoBarrendero.attach(PIN_BARRENDERO);
  servoBodega.attach(PIN_BODEGA);
  servoAdministrador.attach(PIN_ADMINISTRADOR);

  servoBarrendero.write(POSICION_CERRADA);
  servoBodega.write(POSICION_CERRADA);
  servoAdministrador.write(POSICION_CERRADA);

  Serial.println("TimeSnap listo: D9 barrendero, D10 bodega, D11 administrador");
}

void loop() {
  if (Serial.available() > 0) {
    procesarComando(Serial.readStringUntil('\n'));
  }
}
