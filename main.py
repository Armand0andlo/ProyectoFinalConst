from simulacion import simular_inventario

def evaluar_politica(nombre, punto_reorden, cantidad_pedir, replicas=30):
    acum_costo = 0.0
    acum_servicio = 0.0
    acum_perdidas = 0.0
    acum_inv_prom = 0.0
    acum_pedidos = 0.0

    for i in range(replicas):
        res = simular_inventario(
            punto_reorden=punto_reorden,
            cantidad_pedir=cantidad_pedir,
            semilla=i  # Misma semilla por réplica para comparar de forma justa
        )
        acum_costo += res["costo_total"]
        acum_servicio += res["nivel_servicio"]
        acum_perdidas += res["ventas_perdidas"]
        acum_inv_prom += res["inventario_promedio"]
        acum_pedidos += res["num_pedidos"]

    return {
        "nombre": nombre,
        "R": punto_reorden,
        "Q": cantidad_pedir,
        "costo_total": acum_costo / replicas,
        "nivel_servicio": acum_servicio / replicas,
        "ventas_perdidas": acum_perdidas / replicas,
        "inventario_promedio": acum_inv_prom / replicas,
        "num_pedidos": acum_pedidos / replicas
    }

def main():
    escenarios = [
        ("Política Base", 100, 250),
        ("Conservadora (Más stock)", 160, 300),
        ("Pedidos Frecuentes", 140, 180),
    ]

    print(f"{'Escenario':<25} | {'R':>4} | {'Q':>4} | {'Costo Total':>13} | {'Servicio':>9} | {'Perdidas':>8} | {'Inv. Prom':>9}")
    print("-" * 92)

    for nombre, r, q in escenarios:
        resultado = evaluar_politica(nombre, r, q, replicas=30)
        print(
            f"{resultado['nombre']:<25} | "
            f"{resultado['R']:>4} | "
            f"{resultado['Q']:>4} | "
            f"${resultado['costo_total']:>11,.2f} | "
            f"{resultado['nivel_servicio']:>8.2f}% | "
            f"{resultado['ventas_perdidas']:>8.1f} | "
            f"{resultado['inventario_promedio']:>9.1f}"
        )

if __name__ == "__main__":
    main()
    