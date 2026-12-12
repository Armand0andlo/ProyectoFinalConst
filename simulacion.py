import random

def simular_inventario(
    dias=365,
    inventario_inicial=200,
    punto_reorden=100,
    cantidad_pedir=250,
    demanda_media=40,
    demanda_desv=8,
    lead_time_min=2,
    lead_time_max=4,
    costo_almacenamiento=2.0,
    costo_pedido=500.0,
    costo_faltante=45.0,
    semilla=None
):
    if semilla is not None:
        random.seed(semilla)

    inventario = inventario_inicial
    pedido_en_camino = False
    dia_llegada_pedido = 0

    # Acumuladores para variables de salida
    costo_total_almacen = 0.0
    costo_total_pedidos = 0.0
    costo_total_faltantes = 0.0
    total_demanda = 0
    total_ventas_perdidas = 0
    suma_inventario_diario = 0
    num_pedidos = 0

    for dia in range(1, dias + 1):
        # 1. Revisar si llega un pedido hoy
        if pedido_en_camino and dia == dia_llegada_pedido:
            inventario += cantidad_pedir
            pedido_en_camino = False

        # 2. Generar demanda diaria aleatoria (Distribución Normal, mínimo 0)
        demanda = max(0, round(random.gauss(demanda_media, demanda_desv)))
        total_demanda += demanda

        # 3. Atender la demanda
        if inventario >= demanda:
            inventario -= demanda
        else:
            faltante = demanda - inventario
            total_ventas_perdidas += faltante
            costo_total_faltantes += faltante * costo_faltante
            inventario = 0

        # 4. Calcular costo de almacenamiento del día
        costo_total_almacen += inventario * costo_almacenamiento
        suma_inventario_diario += inventario

        # 5. Revisar si se necesita hacer un nuevo pedido
        if inventario <= punto_reorden and not pedido_en_camino:
            pedido_en_camino = True
            tiempo_entrega = random.randint(lead_time_min, lead_time_max)
            dia_llegada_pedido = dia + tiempo_entrega
            costo_total_pedidos += costo_pedido
            num_pedidos += 1

    # Cálculo de métricas finales (KPIs)
    costo_total = costo_total_almacen + costo_total_pedidos + costo_total_faltantes
    demanda_satisfecha = total_demanda - total_ventas_perdidas
    nivel_servicio = (demanda_satisfecha / total_demanda) * 100 if total_demanda > 0 else 100.0
    inventario_promedio = suma_inventario_diario / dias

    return {
        "costo_total": costo_total,
        "costo_almacen": costo_total_almacen,
        "costo_pedidos": costo_total_pedidos,
        "costo_faltantes": costo_total_faltantes,
        "nivel_servicio": nivel_servicio,
        "ventas_perdidas": total_ventas_perdidas,
        "inventario_promedio": inventario_promedio,
        "num_pedidos": num_pedidos
    }