# -*- coding: utf-8 -*-
# Calculadora de inflación usando la Ecuación de Fisher
#
# La ecuación de Fisher dice que:
#   (1 + tasa nominal) = (1 + tasa real) × (1 + inflación)
#
# Despejando la inflación:
#   inflación = (1 + tasa nominal) / (1 + tasa real) - 1

print("=== Calculadora de Inflación (Ecuación de Fisher) ===")
print()

# Le pedimos al usuario que ingrese las tasas como porcentaje (ej: 40 para 40%)
tasa_nominal = float(input("Ingresá la tasa nominal anual (ej: tasa de plazo fijo, en %): "))
tasa_real    = float(input("Ingresá la tasa real anual   (ej: tasa de crédito UVA, en %): "))

# Convertimos los porcentajes a decimales dividiendo por 100 (40% → 0.40)
nominal = tasa_nominal / 100
real    = tasa_real / 100

# Aplicamos la fórmula de Fisher
inflacion = (1 + nominal) / (1 + real) - 1

# Mostramos el resultado convertido de nuevo a porcentaje
print()
print(f"→ La inflación implícita es: {inflacion * 100:.2f}%")
