def mostrar_tabla(productos):
    print("\n=== CÉDULA 1 - PRESUPUESTO DE VENTAS ===\n")
    print("{:<15} {:>12} {:>15} {:>15} {:>15} {:>15} {:>15}".format(
        "Producto", 
        "Unid. 1er", 
        "Precio 1er", 
        "Importe 1er", 
        "Unid. 2do", 
        "Precio 2do", 
        "Importe 2do"
    ))
    print("-" * 100)

    total_1er = 0
    total_2do = 0
    total_anual = 0

    for p in productos:
        print("{:<15} {:>12} {:>15.2f} {:>15,.2f} {:>15} {:>15.2f} {:>15,.2f}".format(
            p["nombre"],
            p["u1"],
            p["p1"],
            p["importe_1"],
            p["u2"],
            p["p2"],
            p["importe_2"]
        ))
        total_1er += p["importe_1"]
        total_2do += p["importe_2"]
        total_anual += p["importe_total"]

    print("-" * 100)
    print("{:<15} {:>12} {:>15} {:>15,.2f} {:>15} {:>15} {:>15,.2f}".format(
        "TOTAL:",
        "",
        "",
        total_1er,
        "",
        "",
        total_2do
    ))
    print("=" * 100)
    print(f"\nTOTAL DE VENTAS ANUAL: ${total_anual:,.2f}")
    print("=" * 100)
    
    return total_1er, total_2do, total_anual


# ==============================
# PROGRAMA PRINCIPAL
# ==============================
productos = []

print("=== PRESUPUESTO DE VENTAS ===")
num_productos = int(input("¿Cuántos productos deseas registrar? "))

for i in range(num_productos):
    print(f"\n--- Producto {i + 1} ---")
    nombre = input("Nombre del producto: ")

    # Datos primer semestre
    u1 = int(input("Unidades a vender (1er semestre): "))
    p1 = float(input("Precio de venta (1er semestre): $"))
    importe_1 = u1 * p1

    # Datos segundo semestre
    u2 = int(input("Unidades a vender (2do semestre): "))
    p2 = float(input("Precio de venta (2do semestre): $"))
    importe_2 = u2 * p2

    # Cálculo total anual
    importe_total = importe_1 + importe_2

    productos.append({
        "nombre": nombre,
        "u1": u1,
        "p1": p1,
        "importe_1": importe_1,
        "u2": u2,
        "p2": p2,
        "importe_2": importe_2,
        "importe_total": importe_total
    })

# Mostrar tabla final y obtener totales
total_1er, total_2do, total_anual = mostrar_tabla(productos)


# ===========================================
# CÉDULA 2 - DETERMINACIÓN DEL SALDO DE CLIENTES Y FLUJO DE ENTRADAS
# ===========================================
print("\n=== CÉDULA 2 - SALDO DE CLIENTES Y FLUJO DE ENTRADAS ===")

saldo_anterior = float(input("\nSaldo de clientes al 31-Dic del año anterior: $"))
ventas_ano_actual = total_anual
total_clientes = saldo_anterior + ventas_ano_actual

print(f"\nTotal de clientes del año: ${total_clientes:,.2f}")

print("\n--- Entradas de efectivo ---")
porcentaje_cobranza_ano_actual = float(input("Porcentaje de cobranza del año actual (%): "))
cobranza_ano_actual = ventas_ano_actual * (porcentaje_cobranza_ano_actual / 100)
cobranza_ano_anterior = saldo_anterior

total_entradas = cobranza_ano_anterior + cobranza_ano_actual
saldo_final_clientes = total_clientes - total_entradas

# Mostrar tabla formateada
print("\n=== TABLA DE SALDO DE CLIENTES Y FLUJO DE ENTRADAS ===\n")
print("{:<45} {:>20}".format("Descripción", "Importe"))
print("-" * 65)
print("{:<45} ${:>19,.2f}".format("Saldo de clientes 31-Dic del año anterior", saldo_anterior))
print("{:<45} ${:>19,.2f}".format("Ventas del año actual", ventas_ano_actual))
print("{:<45} ${:>19,.2f}".format("Total de Clientes del año", total_clientes))
print()
print("{:<45} ${:>19,.2f}".format("Entradas por cobranza del año anterior", cobranza_ano_anterior))
print("{:<45} ${:>19,.2f}".format("Entradas por cobranza del año actual", cobranza_ano_actual))
print("{:<45} ${:>19,.2f}".format("Total de Entradas de Efectivo", total_entradas))
print()
print("{:<45} ${:>19,.2f}".format("Saldo de Clientes al cierre del año", saldo_final_clientes))
print("=" * 65)

# ===========================================
# CÉDULA 3 - PRESUPUESTO DE PRODUCCIÓN
# ===========================================

print("\n=== CÉDULA 3 - PRESUPUESTO DE PRODUCCIÓN ===")

produccion = []

for p in productos:
    print(f"\n--- {p['nombre']} ---")

    # Unidades a vender (obtenidas desde la CÉDULA 1)
    u_vender_1 = p["u1"]
    u_vender_2 = p["u2"]

    print(f"Unidades a vender (1er semestre): {u_vender_1}")
    print(f"Unidades a vender (2do semestre): {u_vender_2}")

    # Inventarios: solo se piden los inventarios finales
    inv_final_1 = int(input("Inventario final (1er semestre): "))
    inv_final_2 = int(input("Inventario final (2do semestre): "))

    # Reglas según tu explicación:
    inv_inicial_1 = inv_final_1              # El inicial del 1er semestre es el mismo final del 1er
    inv_inicial_2 = inv_final_1              # El inicial del 2do semestre es el final del 1er semestre

    # Cálculos por semestre
    total_unidades_1 = u_vender_1 + inv_final_1
    total_unidades_2 = u_vender_2 + inv_final_2

    unid_producir_1 = total_unidades_1 - inv_inicial_1
    unid_producir_2 = total_unidades_2 - inv_inicial_2

    # Totales anuales
    total_vender = u_vender_1 + u_vender_2
    total_inv_inicial = inv_inicial_1             # del primer semestre
    total_inv_final = inv_final_2                 # del segundo semestre
    total_unidades = total_unidades_1 + total_unidades_2
    total_producir = unid_producir_1 + unid_producir_2

    produccion.append({
        "nombre": p["nombre"],
        "vender": [u_vender_1, u_vender_2, total_vender],
        "inv_final": [inv_final_1, inv_final_2, total_inv_final],
        "total_unidades": [total_unidades_1, total_unidades_2, total_unidades],
        "inv_inicial": [inv_inicial_1, inv_inicial_2, total_inv_inicial],
        "producir": [unid_producir_1, unid_producir_2, total_producir]
    })

# ===========================================
# Mostrar resultados formateados
# ===========================================
print("\n\n=== TABLA PRESUPUESTO DE PRODUCCIÓN ===\n")

for p in produccion:
    print(f"\nCÉDULA DE PRODUCCIÓN - {p['nombre'].upper()}")
    print("-" * 65)
    print(f"{'CONCEPTO':<25}{'1er Semestre':>15}{'2do Semestre':>15}{'TOTAL':>10}")
    print("-" * 65)
    print(f"{'Unidades a vender':<25}{p['vender'][0]:>15}{p['vender'][1]:>15}{p['vender'][2]:>10}")
    print(f"{'Inventario final':<25}{p['inv_final'][0]:>15}{p['inv_final'][1]:>15}{p['inv_final'][2]:>10}")
    print(f"{'Total de unidades':<25}{p['total_unidades'][0]:>15}{p['total_unidades'][1]:>15}{p['total_unidades'][2]:>10}")
    print(f"{'Inventario inicial':<25}{p['inv_inicial'][0]:>15}{p['inv_inicial'][1]:>15}{p['inv_inicial'][2]:>10}")
    print(f"{'Unidades a producir':<25}{p['producir'][0]:>15}{p['producir'][1]:>15}{p['producir'][2]:>10}")
    print("-" * 65)

print("\nCálculo total completado para todos los productos.\n")

# ===========================================
# CÉDULA 4 - PRESUPUESTO DE REQUERIMIENTO DE MATERIALES
# ===========================================

print("\n=== CÉDULA 4 - PRESUPUESTO DE REQUERIMIENTO DE MATERIALES ===")

materiales_totales = {
    "A": [0, 0, 0],
    "B": [0, 0, 0],
    "C": [0, 0, 0]
}

requerimientos = []

for p in produccion:
    print(f"\n--- {p['nombre']} ---")

    # Tomamos las unidades a producir desde la Cédula 3
    unid_prod_1 = p["producir"][0]
    unid_prod_2 = p["producir"][1]
    unid_prod_total = p["producir"][2]

    print(f"Unidades a producir (1er semestre): {unid_prod_1}")
    print(f"Unidades a producir (2do semestre): {unid_prod_2}")

    materiales = {}

    for mat in ["A", "B", "C"]:
        print(f"\nMaterial {mat}:")
        req_1 = float(input(f"Requerimiento de material {mat} por unidad (1er semestre): "))
        req_2 = float(input(f"Requerimiento de material {mat} por unidad (2do semestre): "))

        # Total de requerimiento por unidad (promedio o igual si no cambia)
        req_total = (req_1 + req_2) / 2

        # Cálculo total de material requerido
        total_1 = unid_prod_1 * req_1
        total_2 = unid_prod_2 * req_2
        total_mat = total_1 + total_2

        # Guardar en la lista de materiales por producto
        materiales[mat] = {
            "req": [req_1, req_2, req_total],
            "total": [total_1, total_2, total_mat]
        }

        # Sumar a los totales generales por material
        materiales_totales[mat][0] += total_1
        materiales_totales[mat][1] += total_2
        materiales_totales[mat][2] += total_mat

    requerimientos.append({
        "nombre": p["nombre"],
        "unid_prod": [unid_prod_1, unid_prod_2, unid_prod_total],
        "materiales": materiales
    })

# ===========================================
# Mostrar resultados formateados
# ===========================================

print("\n\n=== TABLA PRESUPUESTO DE REQUERIMIENTO DE MATERIALES ===\n")

for r in requerimientos:
    print(f"\nCÉDULA DE MATERIALES - {r['nombre'].upper()}")
    print("-" * 65)
    print(f"{'CONCEPTO':<30}{'1er Sem.':>12}{'2do Sem.':>12}{'TOTAL':>12}")
    print("-" * 65)
    print(f"{'Unidades a producir':<30}{r['unid_prod'][0]:>12,.0f}{r['unid_prod'][1]:>12,.0f}{r['unid_prod'][2]:>12,.0f}")

    for mat in ["A", "B", "C"]:
        data = r["materiales"][mat]
        print(f"\nMaterial {mat}")
        print(f"{'Requerimiento de material':<30}{data['req'][0]:>12.2f}{data['req'][1]:>12.2f}{data['req'][2]:>12.2f}")
        print(f"{'Total de Material ' + mat + ' requerido':<30}{data['total'][0]:>12,.0f}{data['total'][1]:>12,.0f}{data['total'][2]:>12,.0f}")
    print("-" * 65)

# ===========================================
# TOTALES GENERALES DE REQUERIMIENTOS
# ===========================================

print("\n=== TOTAL DE REQUERIMIENTOS DE MATERIALES ===")
print("-" * 65)
print(f"{'MATERIAL':<15}{'1er Sem.':>15}{'2do Sem.':>15}{'TOTAL':>15}")
print("-" * 65)

for mat in ["A", "B", "C"]:
    print(f"{mat:<15}{materiales_totales[mat][0]:>15,.0f}{materiales_totales[mat][1]:>15,.0f}{materiales_totales[mat][2]:>15,.0f}")
print("-" * 65)

print("\nCálculo completado de la Cédula 4.\n")

# ===========================================
# CÉDULA 5 - PRESUPUESTO DE COMPRAS DE MATERIALES
# ===========================================

print("\n=== CÉDULA 5 - PRESUPUESTO DE COMPRAS DE MATERIALES ===")

# Datos fijos (según el formato de la tabla)
inventarios_finales = {"A": [5000, 3000], "B": [3000, 2500], "C": [2000, 1800]}
inventarios_iniciales = {"A": [5000, 5000], "B": [3000, 3000], "C": [2000, 2000]}
precios_compra = {"A": [10.0, 12.0], "B": [2.0, 3.0], "C": [1.0, 2.0]}

compras_materiales = []

for mat in ["A", "B", "C"]:
    req_1 = materiales_totales[mat][0]
    req_2 = materiales_totales[mat][1]
    req_total = materiales_totales[mat][2]

    inv_final_1, inv_final_2 = inventarios_finales[mat]
    inv_inicial_1, inv_inicial_2 = inventarios_iniciales[mat]
    precio_1, precio_2 = precios_compra[mat]

    # Totales por semestre
    total_mat_1 = req_1 + inv_final_1
    total_mat_2 = req_2 + inv_final_2

    mat_comprar_1 = total_mat_1 - inv_inicial_1
    mat_comprar_2 = total_mat_2 - inv_inicial_2
    mat_comprar_total = mat_comprar_1 + mat_comprar_2

    total_1 = mat_comprar_1 * precio_1
    total_2 = mat_comprar_2 * precio_2
    total_general = total_1 + total_2

    compras_materiales.append({
        "material": mat,
        "req": [req_1, req_2, req_total],
        "inv_final": [inv_final_1, inv_final_2],
        "inv_inicial": [inv_inicial_1, inv_inicial_2],
        "total_mat": [total_mat_1, total_mat_2],
        "comprar": [mat_comprar_1, mat_comprar_2, mat_comprar_total],
        "precio": [precio_1, precio_2],
        "total": [total_1, total_2, total_general]
    })

# ===========================================
# Mostrar resultados formateados
# ===========================================

print("\n\n=== TABLA PRESUPUESTO DE COMPRAS DE MATERIALES ===\n")

compras_totales = [0, 0, 0]

for c in compras_materiales:
    print(f"\nMaterial {c['material']}")
    print("-" * 65)
    print(f"{'CONCEPTO':<30}{'1er Sem.':>12}{'2do Sem.':>12}{'TOTAL':>12}")
    print("-" * 65)
    print(f"{'Requerimiento de materiales':<30}{c['req'][0]:>12,.0f}{c['req'][1]:>12,.0f}{c['req'][2]:>12,.0f}")
    print(f"{'Inventario Final':<27}{c['inv_final'][0]:>12,.0f}{c['inv_final'][1]:>12,.0f}")
    print(f"{'Total de Materiales':<30}{c['total_mat'][0]:>12,.0f}{c['total_mat'][1]:>12,.0f}{sum(c['total_mat']):>12,.0f}")
    print(f" {'Inventario Inicial':<27}{c['inv_inicial'][0]:>12,.0f}{c['inv_inicial'][1]:>12,.0f}")
    print(f"{'Material a comprar':<30}{c['comprar'][0]:>12,.0f}{c['comprar'][1]:>12,.0f}{c['comprar'][2]:>12,.0f}")
    print(f"{'Precio de Compra':<30}${c['precio'][0]:>11.2f}${c['precio'][1]:>11.2f}")
    print(f"{'Total de Material ' + c['material'] + ':':<30}${c['total'][0]:>11,.0f}${c['total'][1]:>11,.0f}${c['total'][2]:>11,.0f}")
    print("-" * 65)

    # Sumar totales generales
    compras_totales[0] += c["total"][0]
    compras_totales[1] += c["total"][1]
    compras_totales[2] += c["total"][2]

print("\n=== COMPRAS TOTALES ===")
print("-" * 65)
print(f"{'':<30}${compras_totales[0]:>11,.0f}${compras_totales[1]:>11,.0f}${compras_totales[2]:>11,.0f}")
print("-" * 65)

print("\nCálculo completado de la Cédula 5.\n")

# ===========================================
# CÉDULA 6 - DETERMINACIÓN DEL SALDO DE PROVEEDORES Y FLUJO DE SALIDAS
# ===========================================

print("\n=== CÉDULA 6 - DETERMINACIÓN DEL SALDO DE PROVEEDORES Y FLUJO DE SALIDAS ===")

# Datos fijos según redacción y cedula 5
saldo_proveedores_2015 = 33500       # Redacción. Balance 2015
compras_2016 = 2141010               # (5. Presupuesto de Compras)
pago_proveedores_2015 = 33500        # Redacción. 100%
pago_proveedores_2016 = 1070505      # Redacción. 50%

# Cálculos
total_proveedores_2016 = saldo_proveedores_2015 + compras_2016
total_salidas_2016 = pago_proveedores_2015 + pago_proveedores_2016
saldo_final_proveedores_2016 = total_proveedores_2016 - total_salidas_2016

# ===========================================
# Mostrar resultados en formato tabla
# ===========================================

print("\n-------------------------------------------------------------")
print("DESCRIPCIÓN".ljust(35), "IMPORTE".rjust(15), "TOTAL".rjust(15))
print("-------------------------------------------------------------")
print(f"Saldo de Proveedores 31-Dic-2015{'':<10}{saldo_proveedores_2015:>15,.0f}")
print(f"Compras 2016{'':<29}{compras_2016:>15,.0f}")
print(f"{'Total de Proveedores 2016':<45}{total_proveedores_2016:>15,.0f}")
print()
print("Salidas de Efectivo:")
print(f"  Por Proveedores del 2015{'':<16}{pago_proveedores_2015:>15,.0f}")
print(f"  Por Proveedores del 2016{'':<16}{pago_proveedores_2016:>15,.0f}")
print(f"{'  Total de Salidas 2016:':<45}{total_salidas_2016:>15,.0f}")
print()
print(f"{'Saldo de Proveedores del 2016':<45}${saldo_final_proveedores_2016:>15,.0f} ")
print("-------------------------------------------------------------")

print("\nCálculo completado de la Cédula 6.\n")

# ===========================================
# CÉDULA 7 - PRESUPUESTO DE MANO DE OBRA DIRECTA
# ===========================================

print("\n=== CÉDULA 7 - PRESUPUESTO DE MANO DE OBRA DIRECTA ===")

# Datos de unidades a producir (del 3. Presupuesto de Producción)
productos = [
    {"nombre": "CL", "u1": 12000, "u2": 6500},
    {"nombre": "CE", "u1": 13500, "u2": 10800},
    {"nombre": "CR", "u1": 7000,  "u2": 7500}
]

# Valores de redacción (horas requeridas y cuota por hora)
horas_requeridas = {
    "CL": 2.0,
    "CE": 1.0,
    "CR": 1.5
}

cuota_hora = {
    "1er": 15.00,
    "2do": 18.00
}

# Lista para almacenar resultados
mod = []

# Cálculos por producto
for p in productos:
    nombre = p["nombre"]
    u1 = p["u1"]
    u2 = p["u2"]

    horas_unidad = horas_requeridas[nombre]
    cuota_1 = cuota_hora["1er"]
    cuota_2 = cuota_hora["2do"]

    # Cálculo de horas requeridas
    horas_1 = u1 * horas_unidad
    horas_2 = u2 * horas_unidad
    horas_total = horas_1 + horas_2

    # Cálculo del importe de M.O.D.
    importe_1 = horas_1 * cuota_1
    importe_2 = horas_2 * cuota_2
    importe_total = importe_1 + importe_2

    mod.append({
        "nombre": nombre,
        "u1": u1,
        "u2": u2,
        "u_total": u1 + u2,
        "horas_unidad": horas_unidad,
        "horas": [horas_1, horas_2, horas_total],
        "cuota": [cuota_1, cuota_2],
        "importe": [importe_1, importe_2, importe_total]
    })

# Totales generales
total_horas_1 = sum(p["horas"][0] for p in mod)
total_horas_2 = sum(p["horas"][1] for p in mod)
total_horas = total_horas_1 + total_horas_2

total_mod_1 = sum(p["importe"][0] for p in mod)
total_mod_2 = sum(p["importe"][1] for p in mod)
total_mod = total_mod_1 + total_mod_2

# ===========================================
# Mostrar resultados
# ===========================================

for p in mod:
    print(f"\nPRODUCTO {p['nombre']}")
    print("-" * 65)
    print(f"{'CONCEPTO':<30}{'1er Semestre':>15}{'2do Semestre':>15}{'Total':>10}")
    print("-" * 65)
    print(f"{'Unidades a producir':<30}{p['u1']:>15,.0f}{p['u2']:>15,.0f}{p['u_total']:>10,.0f}")
    print(f"{'Horas requeridas por unidad':<30}{p['horas_unidad']:>15.1f}{p['horas_unidad']:>15.1f}{p['horas_unidad']:>10.1f}  ")
    print(f"{'Total de horas requeridas':<30}{p['horas'][0]:>15,.0f}{p['horas'][1]:>15,.0f}{p['horas'][2]:>10,.0f}")
    print(f"{'Cuota por hora':<30}${p['cuota'][0]:>14.2f}${p['cuota'][1]:>14.2f}{'':>10}  ")
    print(f"{'Importe de M.O.D.':<30}${p['importe'][0]:>14,.0f}${p['importe'][1]:>14,.0f}${p['importe'][2]:>9,.0f}")
    print("-" * 65)

# Totales generales
print("\nTOTAL GENERAL")
print("-" * 65)
print(f"{'Total de horas requeridas por semestre':<30}{total_horas_1:>15,.0f}{total_horas_2:>15,.0f}{total_horas:>10,.0f}")
print(f"{'Total de M.O.D. por semestre':<30}${total_mod_1:>14,.0f}${total_mod_2:>14,.0f}${total_mod:>9,.0f}")
print("-" * 65)

print("\nCálculo completado de la Cédula 7.\n")

# ===========================================
# CÉDULA 8 - PRESUPUESTO DE GASTOS INDIRECTOS DE FABRICACIÓN
# ===========================================

print("\n=== CÉDULA 8 - PRESUPUESTO DE GASTOS INDIRECTOS DE FABRICACIÓN ===")

# Datos base
gastos = {
    "Depreciación": {"s1": 40000, "s2": 40000},  # Redacción
    "Seguros": {"s1": 12500, "s2": 12500},
    "Mantenimiento": {"s1": 33000, "s2": 25000},
    "Energéticos": {"s1": 40000, "s2": 35000},
    "Varios": {"s1": 12500, "s2": 12500}
}

# Total horas de M.O.D. anual (de la Cédula 7)
total_horas_mod_anual = 83050  # (Redacción tomada del presupuesto anterior)

# Calcular totales de G.I.F.
total_s1 = sum(v["s1"] for v in gastos.values())
total_s2 = sum(v["s2"] for v in gastos.values())
total_anual = total_s1 + total_s2

# Calcular costo por hora de G.I.F.
costo_hora_gif = total_anual / total_horas_mod_anual

# ===========================================
# Mostrar resultados
# ===========================================

print("\nPRESUPUESTO DE GASTOS INDIRECTOS DE FABRICACIÓN")
print("-" * 70)
print(f"{'CONCEPTO':<25}{'1er Semestre':>15}{'2do Semestre':>15}{'TOTAL 2016':>15}")
print("-" * 70)

for concepto, valores in gastos.items():
    total = valores["s1"] + valores["s2"]
    if concepto == "Depreciación":
        print(f"{concepto:<25}${valores['s1']:>14,.0f}${valores['s2']:>14,.0f}${total:>14,.0f}")
    else:
        print(f"{concepto:<25}${valores['s1']:>14,.0f}${valores['s2']:>14,.0f}${total:>14,.0f}")

print("-" * 70)
print(f"{'Total G.I.F. por semestre':<25}${total_s1:>14,.0f}${total_s2:>14,.0f}${total_anual:>14,.0f}")
print("-" * 70)

print("\nCoeficiente para determinar el costo por hora de G.I.F.")
print(f"{'Total de G.I.F.':<40}${total_anual:>14,.0f}")
print(f"{'Total horas M.O.D. Anual':<40}{total_horas_mod_anual:>14,.0f} ")
print(f"{'Costo por Hora de G.I.F.':<40}${costo_hora_gif:>14.2f}")
print("-" * 70)

print("\nCálculo completado de la Cédula 8.\n")

# ===========================================
# CÉDULA 9 - PRESUPUESTO DE GASTOS DE OPERACIÓN
# ===========================================

print("\n=== CÉDULA 9 - PRESUPUESTO DE GASTOS DE OPERACIÓN ===")

# Ventas proyectadas (de la Cédula 1 o 2)
ventas_s1 = 8675000   # 1er semestre
ventas_s2 = 8558000   # 2do semestre
ventas_total = ventas_s1 + ventas_s2

# Cálculo de comisiones (1% de las ventas proyectadas)
comisiones_s1 = ventas_s1 * 0.01
comisiones_s2 = ventas_s2 * 0.01
comisiones_total = comisiones_s1 + comisiones_s2

# Otros datos del presupuesto (Depreciación = Redacción)
gastos_operacion = {
    "Depreciación": {"s1": 7500, "s2": 7500},  # Redacción
    "Sueldos y Salarios": {"s1": 125000, "s2": 125000},
    "Comisiones": {"s1": comisiones_s1, "s2": comisiones_s2},
    "Varios": {"s1": 10000, "s2": 8000},
    "Intereses del Préstamo": {"s1": 2500, "s2": 2500}
}

# Calcular totales
total_s1 = sum(v["s1"] for v in gastos_operacion.values())
total_s2 = sum(v["s2"] for v in gastos_operacion.values())
total_anual = total_s1 + total_s2

# ===========================================
# Mostrar resultados
# ===========================================

print("\nPRESUPUESTO DE GASTOS DE OPERACIÓN")
print("-" * 75)
print(f"{'CONCEPTO':<30}{'1er Semestre':>15}{'2do Semestre':>15}{'TOTAL 2016':>15}")
print("-" * 75)

for concepto, valores in gastos_operacion.items():
    total = valores["s1"] + valores["s2"]
    if concepto == "Depreciación":
        print(f"{concepto:<30}${valores['s1']:>14,.0f}${valores['s2']:>14,.0f}${total:>14,.0f}")
    elif concepto == "Comisiones":
        print(f"{concepto:<30}${valores['s1']:>14,.0f}${valores['s2']:>14,.0f}${total:>14,.0f} ")
    else:
        print(f"{concepto:<30}${valores['s1']:>14,.0f}${valores['s2']:>14,.0f}${total:>14,.0f}")

print("-" * 75)
print(f"{'Total de Gastos de Operación:':<30}${total_s1:>14,.0f}${total_s2:>14,.0f}${total_anual:>14,.0f}")
print("-" * 75)

print("\nCálculo completado de la Cédula 9.\n")

# ===========================================
# CÉDULA 10 - DETERMINACIÓN DEL COSTO UNITARIO DE PRODUCTOS TERMINADOS
# ===========================================

print("\n=== CÉDULA 10 - DETERMINACIÓN DEL COSTO UNITARIO DE PRODUCTOS TERMINADOS ===")

# Costo por hora de G.I.F. (Del 8. Presupuesto de Gastos de Fabricación)
costo_gif_hora = 3.17

# ===========================================
# PRODUCTO CL
# ===========================================
producto_CL = {
    "Material A": {"Costo": 12.00, "Cantidad": 1.0},
    "Material B": {"Costo": 3.00, "Cantidad": 0.5},
    "Material C": {"Costo": 2.00, "Cantidad": 10.0},
    "Mano de Obra": {"Costo": 18.00, "Cantidad": 2.0},
    "Gastos Indirectos de Fabricación": {"Costo": costo_gif_hora, "Cantidad": 2.0}
}

# ===========================================
# PRODUCTO CE
# ===========================================
producto_CE = {
    "Material A": {"Costo": 12.00, "Cantidad": 1.2},
    "Material B": {"Costo": 3.00, "Cantidad": 0.6},
    "Material C": {"Costo": 2.00, "Cantidad": 25.0},
    "Mano de Obra": {"Costo": 18.00, "Cantidad": 1.0},
    "Gastos Indirectos de Fabricación": {"Costo": costo_gif_hora, "Cantidad": 1.0}
}

# ===========================================
# PRODUCTO CR
# ===========================================
producto_CR = {
    "Material A": {"Costo": 12.00, "Cantidad": 2.0},
    "Material B": {"Costo": 3.00, "Cantidad": 1.0},
    "Material C": {"Costo": 2.00, "Cantidad": 5.0},
    "Mano de Obra": {"Costo": 18.00, "Cantidad": 1.5},
    "Gastos Indirectos de Fabricación": {"Costo": costo_gif_hora, "Cantidad": 1.5}
}


# Función para calcular y mostrar cada producto
def calcular_costo_unitario(nombre_producto, datos):
    print(f"\n{nombre_producto}")
    print("-" * 65)
    print(f"{'Descripción':<35}{'Costo':>10}{'Cantidad':>10}{'Costo Unitario':>15}")
    print("-" * 65)
    total = 0
    for desc, valores in datos.items():
        costo_unitario = valores["Costo"] * valores["Cantidad"]
        total += costo_unitario
        if "Mano de Obra" in desc:
            nota = " "
        elif "Material" in desc and desc != "Material A":
            nota = " "
        elif desc == "Material A":
            nota = " "
        elif "Gastos Indirectos" in desc:
            nota = " "
        else:
            nota = ""
        print(f"{desc:<35}${valores['Costo']:>9.2f}{valores['Cantidad']:>10.2f}${costo_unitario:>14.2f}{nota}")
    print("-" * 65)
    print(f"{'Costo Unitario Total':<55}${total:>8.2f}")
    print("-" * 65)
    return total


# Mostrar cada producto
costo_CL = calcular_costo_unitario("PRODUCTO CL", producto_CL)
costo_CE = calcular_costo_unitario("PRODUCTO CE", producto_CE)
costo_CR = calcular_costo_unitario("PRODUCTO CR", producto_CR)

print("\nResumen de Costos Unitarios:")
print(f"PRODUCTO CL: ${costo_CL:.2f}")
print(f"PRODUCTO CE: ${costo_CE:.2f}")
print(f"PRODUCTO CR: ${costo_CR:.2f}")

print("\nCálculo completado de la Cédula 10.\n")


# ===========================================
# CÉDULA 11 - VALUACIÓN DE INVENTARIOS FINALES
# ===========================================

print("\n=== CÉDULA 11 - VALUACIÓN DE INVENTARIOS FINALES ===")

# ===========================================
# INVENTARIO FINAL DE MATERIALES
# ===========================================
inventario_materiales = {
    "Material A": {"Unidades": 3000, "CostoUnitario": 12.00},
    "Material B": {"Unidades": 2500, "CostoUnitario": 3.00},
    "Material C": {"Unidades": 1800, "CostoUnitario": 2.00}
}

def calcular_inventario(nombre_tabla, inventario):
    print(f"\n{nombre_tabla}")
    print("-" * 65)
    print(f"{'Descripción':<35}{'Unidades':>10}{'Costo Unitario':>15}{'Costo Total':>15}")
    print("-" * 65)
    total = 0
    for desc, valores in inventario.items():
        costo_total = valores["Unidades"] * valores["CostoUnitario"]
        total += costo_total
        print(f"{desc:<35}{valores['Unidades']:>10,.0f}${valores['CostoUnitario']:>14.2f}${costo_total:>14,.2f}")
    print("-" * 65)
    print(f"{'Total ' + nombre_tabla:<60}${total:>8,.2f}")
    print("-" * 65)
    return total


# ===========================================
# INVENTARIO FINAL DE PRODUCTO TERMINADO
# ===========================================
inventario_productos = {
    "Producto CL": {"Unidades": 6500, "CostoUnitario": 75.83},
    "Producto CE": {"Unidades": 7500, "CostoUnitario": 87.37},
    "Producto CR": {"Unidades": 5000, "CostoUnitario": 68.75}
}


# Mostrar cálculos
total_materiales = calcular_inventario("INVENTARIO FINAL DE MATERIALES", inventario_materiales)
total_productos = calcular_inventario("INVENTARIO FINAL DE PRODUCTO TERMINADO", inventario_productos)

# Resumen general
print("\nResumen de Valuación de Inventarios Finales:")
print(f"Inventario Final de Materiales: ${total_materiales:,.2f}")
print(f"Inventario Final de Producto Terminado: ${total_productos:,.2f}")

print("\nCálculo completado de la Cédula 11.\n")

print("\n=======================================Presupuesto Financiero==============================================\n")

# ===========================================
# ESTADO DE COSTO DE PRODUCCIÓN Y VENTAS
# MAQUILADOS MEXICANOS, S.A.
# PRESUPUESTO DEL 1 DE ENERO AL 31 DE DICIEMBRE DEL 2016
# ===========================================

print("\n=== MAQUILADOS MEXICANOS, S.A. ===")
print("ESTADO DE COSTO DE PRODUCCIÓN Y VENTAS")
print("Presupuesto del 1 de Enero al 31 de Diciembre del 2016\n")

# Datos
saldo_inicial_materiales = 45000
compras_materiales = 2141010
inventario_final_materiales = 47100
mano_obra_directa = 1350900
gastos_fabricacion = 263000
inventario_inicial_productos = 135000
inventario_final_productos = 1491919

# Cálculos
material_disponible = saldo_inicial_materiales + compras_materiales
materiales_utilizados = material_disponible - inventario_final_materiales
costo_produccion = materiales_utilizados + mano_obra_directa + gastos_fabricacion
total_produccion_disponible = costo_produccion + inventario_inicial_productos
costo_ventas = total_produccion_disponible - inventario_final_productos

# Impresión del Estado de Costo de Producción y Ventas
print(f"{'Saldo Inicial de Materiales':<45}{saldo_inicial_materiales:>15,.0f}")
print(f"{'(+) Compras de Materiales':<45}{compras_materiales:>15,.0f}")
print(f"{'(=) Material Disponible':<45}{material_disponible:>15,.0f}")
print(f"{'(-) Inventario Final de Materiales':<45}{inventario_final_materiales:>15,.0f}")
print(f"{'(=) Materiales Utilizados':<45}{materiales_utilizados:>15,.0f}")
print(f"{'(+) Mano de Obra Directa':<45}{mano_obra_directa:>15,.0f}")
print(f"{'(+) Gastos de Fabricación Indirectos':<45}{gastos_fabricacion:>15,.0f}")
print(f"{'(=) Costo de Producción':<45}{costo_produccion:>15,.0f}")
print(f"{'(+) Inventario Inicial de Productos Terminados':<45}{inventario_inicial_productos:>15,.0f}")
print(f"{'(=) Total de Producción Disponible':<45}{total_produccion_disponible:>15,.0f}")
print(f"{'(-) Inventario Final de Productos Terminados':<45}{inventario_final_productos:>15,.0f}")
print(f"{'(=) Costo de Ventas':<45}${costo_ventas:>14,.0f}\n")

print("===========================================")
print("Cálculo completado del Estado de Costo de Producción y Ventas.\n")


# ===========================================
# ESTADO DE RESULTADOS PRESUPUESTADO
# MAQUILADOS MEXICANOS, S.A.
# PRESUPUESTO DEL 1 DE ENERO AL 31 DE DICIEMBRE DEL 2016
# ===========================================

print("\n=== MAQUILADOS MEXICANOS, S.A. ===")
print("ESTADO DE RESULTADOS")
print("Presupuesto del 1 de Enero al 31 de Diciembre del 2016\n")

# Datos base
ventas = 17233000
costo_ventas = 2395891
gastos_operacion = 460330
tasa_isr = 0.30
tasa_ptu = 0.10

# Cálculos
utilidad_bruta = ventas - costo_ventas
utilidad_operacion = utilidad_bruta - gastos_operacion
isr = utilidad_operacion * tasa_isr
ptu = utilidad_operacion * tasa_ptu
utilidad_neta = utilidad_operacion - isr - ptu

# Impresión del Estado de Resultados
print(f"{'Ventas':<45}${ventas:>14,.0f}")
print(f"{'Costo de Ventas':<45}{costo_ventas:>15,.0f}")
print(f"{'Utilidad Bruta':<45}{utilidad_bruta:>15,.0f}")
print(f"{'Gastos de Operación':<45}{gastos_operacion:>15,.0f}")
print(f"{'Utilidad de Operación':<45}{utilidad_operacion:>15,.0f}")
print(f"{'ISR':<45}{isr:>15,.0f}")
print(f"{'PTU':<45}{ptu:>15,.0f}")
print(f"{'Utilidad Neta':<45}${utilidad_neta:>14,.0f}\n")

print("===========================================")
print("Cálculo completado del Estado de Resultados Presupuestado.\n")

# ===========================================
# ESTADO DE FLUJO DE EFECTIVO PRESUPUESTADO
# MAQUILADOS MEXICANOS, S.A.
# PRESUPUESTO DEL 1 DE ENERO AL 31 DE DICIEMBRE DEL 2016
# ===========================================

print("\n=== MAQUILADOS MEXICANOS, S.A. ===")
print("ESTADO DE FLUJO DE EFECTIVO")
print("Presupuesto del 1 de Enero al 31 de Diciembre del 2016\n")

# Datos base
saldo_inicial_efectivo = 100000
cobranza_2016 = 13786400
cobranza_2015 = 80000

proveedores_2016 = 1070505
proveedores_2015 = 33500
pago_mano_obra = 1350900
pago_gastos_indirectos = 183000
pago_gastos_operacion = 445330
compra_activo_fijo = 85000
pago_isr_2015 = 50000
pago_isr_2016 = 0

# Cálculos
total_entradas = cobranza_2016 + cobranza_2015
efectivo_disponible = saldo_inicial_efectivo + total_entradas

total_salidas = (
    proveedores_2016 + proveedores_2015 +
    pago_mano_obra + pago_gastos_indirectos +
    pago_gastos_operacion + compra_activo_fijo +
    pago_isr_2015 + pago_isr_2016
)

flujo_efectivo_actual = efectivo_disponible - total_salidas

# Impresión del Estado de Flujo de Efectivo
print(f"{'Saldo Inicial de Efectivo':<45}${saldo_inicial_efectivo:>14,.0f}\n")

print("Entradas:")
print(f"{'Cobranza 2016':<45}${cobranza_2016:>14,.0f}")
print(f"{'Cobranza 2015':<45}${cobranza_2015:>14,.0f}")
print(f"{'Total de Entradas':<45}${total_entradas:>14,.0f}")
print(f"{'Efectivo Disponible':<45}${efectivo_disponible:>14,.0f}\n")

print("Salidas:")
print(f"{'Proveedores 2016':<45}${proveedores_2016:>14,.0f}")
print(f"{'Proveedores 2015':<45}${proveedores_2015:>14,.0f}")
print(f"{'Pago Mano de Obra Directa':<45}${pago_mano_obra:>14,.0f}")
print(f"{'Pago Gastos Indirectos de Fabricación':<45}${pago_gastos_indirectos:>14,.0f}")
print(f"{'Pago de Gastos de Operación':<45}${pago_gastos_operacion:>14,.0f}")
print(f"{'Compra de Activo Fijo (Maquinaria)':<45}${compra_activo_fijo:>14,.0f}")
print(f"{'Pago ISR 2015':<45}${pago_isr_2015:>14,.0f}")
print(f"{'Pago ISR 2016':<45}${pago_isr_2016:>14,.0f}")
print(f"{'Total de Salidas':<45}${total_salidas:>14,.0f}\n")

print(f"{'Flujo de Efectivo Actual':<45}${flujo_efectivo_actual:>14,.0f}\n")

print("===========================================")
print("Cálculo completado del Estado de Flujo de Efectivo Presupuestado.\n")


# === MAQUILADOS MEXICANOS, S.A. ===
# BALANCE GENERAL PRESUPUESTADO AL 31 DE DICIEMBRE DEL 2016

print("\n=== MAQUILADOS MEXICANOS, S.A. ===")
print("BALANCE GENERAL")
print("Presupuesto al 31 de Diciembre del 2016\n")

# === Variables que vienen de otras cédulas ===
efectivo = flujo_efectivo_actual                # Del Estado de Flujo de Efectivo
clientes = 3446600                              # Del 2. Determinación del saldo de clientes
inventario_materiales = 47100                   # Del 11. Valuación de Inventarios Finales
inventario_producto_terminado = 1491919         # Del 11. Valuación de Inventarios Finales
utilidad_del_ejercicio = utilidad_neta          # Del Estado de Resultados
proveedores = 1070505                           # Del 6. Determinación del saldo de proveedores
ptu_por_pagar = 1437678                         # Del Estado de Resultados

# === Variables por redacción (valores directos) ===
deudores_diversos = 35000
funcionarios_empleados = 10500
terreno = 905000
planta_y_equipo = 1585000
depreciacion_acumulada = -745000
documentos_por_pagar = 95000
isr_por_pagar = 4313034
prestamos_bancarios = 120000
capital_contribuido = 1500000
capital_ganado = 362000

# === Cálculos ===
# Activos Circulantes
total_activos_circulantes = (
    efectivo + clientes + deudores_diversos +
    funcionarios_empleados + inventario_materiales +
    inventario_producto_terminado
)

# Activos No Circulantes
total_activos_no_circulantes = terreno + planta_y_equipo + depreciacion_acumulada

# Total Activo
activo_total = total_activos_circulantes + total_activos_no_circulantes

# Pasivo Corto Plazo
total_pasivo_corto_plazo = proveedores + documentos_por_pagar + isr_por_pagar + ptu_por_pagar

# Pasivo Largo Plazo
total_pasivo_largo_plazo = prestamos_bancarios

# Total Pasivo
pasivo_total = total_pasivo_corto_plazo + total_pasivo_largo_plazo

# Capital Contable
total_capital_contable = capital_contribuido + capital_ganado + utilidad_del_ejercicio

# Suma de Pasivo y Capital
suma_pasivo_capital = pasivo_total + total_capital_contable


# === Impresión del Balance General ===
print("ACTIVO")
print("Circulante")
print(f"{'Efectivo':<45}${efectivo:>14,.0f}")
print(f"{'Clientes':<45}${clientes:>14,.0f}")
print(f"{'Deudores Diversos':<45}${deudores_diversos:>14,.0f}")
print(f"{'Funcionarios y Empleados':<45}${funcionarios_empleados:>14,.0f}")
print(f"{'Inventario de Materiales':<45}${inventario_materiales:>14,.0f}")
print(f"{'Inventario de Producto Terminado':<45}${inventario_producto_terminado:>14,.0f}")
print(f"{'Total de Activos Circulantes:':<45}${total_activos_circulantes:>14,.0f}\n")

print("No Circulante")
print(f"{'Terreno':<45}${terreno:>14,.0f}")
print(f"{'Planta y Equipo':<45}${planta_y_equipo:>14,.0f}")
print(f"{'Depreciación Acumulada':<45}${depreciacion_acumulada:>14,.0f}")
print(f"{'Total Activos No Circulante:':<45}${total_activos_no_circulantes:>14,.0f}\n")

print(f"{'ACTIVO TOTAL':<45}${activo_total:>14,.0f}\n")

print("PASIVO")
print("Corto Plazo")
print(f"{'Proveedores':<45}${proveedores:>14,.0f}")
print(f"{'Documentos por Pagar':<45}${documentos_por_pagar:>14,.0f}")
print(f"{'ISR por Pagar':<45}${isr_por_pagar:>14,.0f}")
print(f"{'PTU por Pagar':<45}${ptu_por_pagar:>14,.0f}")
print(f"{'Total de Pasivo Corto Plazo:':<45}${total_pasivo_corto_plazo:>14,.0f}\n")

print("Largo Plazo")
print(f"{'Préstamos Bancarios':<45}${prestamos_bancarios:>14,.0f}")
print(f"{'Total de Pasivo Largo Plazo:':<45}${total_pasivo_largo_plazo:>14,.0f}\n")

print(f"{'PASIVO TOTAL':<45}${pasivo_total:>14,.0f}\n")

print("CAPITAL CONTABLE")
print(f"{'Capital Contribuido':<45}${capital_contribuido:>14,.0f}")
print(f"{'Capital Ganado':<45}${capital_ganado:>14,.0f}")
print(f"{'Utilidad del Ejercicio':<45}${utilidad_del_ejercicio:>14,.0f}")
print(f"{'Total de Capital Contable:':<45}${total_capital_contable:>14,.0f}\n")

print(f"{'SUMA DE PASIVO Y CAPITAL':<45}${suma_pasivo_capital:>14,.0f}\n")

print("===========================================")
print("Cálculo completado del Balance General Presupuestado.\n")