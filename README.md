# Temperature Monitor

Mayor a 80°C → Alarma
Menor o igual a 80°C → Normal
Temperaturas negativas → Error de sensor
Datos inválidos → Error de usuario
Temperaturas negativas → error de sensor
Aplicación simple en Python para monitorear la temperatura de un equipo industrial.

## Funcionalidades

- Detecta sobrecalentamiento
- Genera alarma si la temperatura supera los 80°C
- Valida errores de sensor

## Reglas del sistema

- Temperatura > 80°C → ALARMA
- Temperatura <= 80°C → NORMAL
- Temperaturas negativas → Error de lectura

## Archivos

- `main.py` → ejecución principal
- `temperature.py` → lógica del sistema
- `tests/` → pruebas automáticas

## Autor

Proyecto realizado con Git y GitHub.

Linea de prueba