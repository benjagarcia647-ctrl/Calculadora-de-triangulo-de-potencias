# Calculadora de triángulo de potencias y corrección de cos(phi)
# Autor: Benjamin García López
import math

print("=== Corrección del Factor de Potencia ===")
print("1. Sistema monofásico")
print("2. Sistema trifásico (banco en triángulo)")

sistema = input("Elige el tipo de sistema (1-2): ").strip()

if sistema not in ("1", "2"):
    print("Opción no válida. Elige 1 o 2.")
else:
    try:
        P = float(input("Potencia activa P (kW): "))
        V = float(input("Tensión de línea/fase V (V): "))
        f = float(input("Frecuencia f (Hz, ej. 50): "))
        cos1 = float(input("Factor de potencia actual cos(phi1) (ej. 0.72): "))
        cos2 = float(input("Factor de potencia objetivo cos(phi2) (ej. 0.95): "))

        if P <= 0 or V <= 0 or f <= 0:
            print("P, V y f deben ser mayores que 0.")
        elif not (0 < cos1 <= 1 and 0 < cos2 <= 1):
            print("Los factores de potencia deben estar entre 0 y 1.")
        elif cos2 <= cos1:
            print("El cos(phi) objetivo debe ser mayor que el actual.")
        else:
            phi1 = math.acos(cos1)
            phi2 = math.acos(cos2)

            Q1 = P * math.tan(phi1)
            S1 = P / cos1
            Q2 = P * math.tan(phi2)
            S2 = P / cos2
            Qc = Q1 - Q2  # kVAr necesarios

            # Capacitancia (en microfaradios)
            if sistema == "1":
                C_uF = (Qc * 1000) / (2 * math.pi * f * V**2) * 1e6
                etiqueta_c = "Capacitancia total"
            else:
                C_uF = (Qc * 1000) / (3 * 2 * math.pi * f * V**2) * 1e6
                etiqueta_c = "Capacitancia por fase (en triángulo)"

            print("\n--- Resultados ---")
            print(f"Antes:   S1 = {S1:.2f} kVA | Q1 = {Q1:.2f} kVAr")
            print(f"Después: S2 = {S2:.2f} kVA | Q2 = {Q2:.2f} kVAr")
            print(f"Banco de capacitores necesario: Qc = {Qc:.2f} kVAr")
            print(f"{etiqueta_c}: {C_uF:.2f} µF")

    except ValueError:
        print("Error: ingresá solo números válidos (usá punto para decimales).")
