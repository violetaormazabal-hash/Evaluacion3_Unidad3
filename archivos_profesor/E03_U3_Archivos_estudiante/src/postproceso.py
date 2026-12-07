
"""Postproceso y verificacion de resultados de la viga bicapa."""

import csv
import json
import math
from pathlib import Path

from referencia import referencia
from verificaciones import equilibrio, convergencia
from malla_2d import crear_malla, fuerzas_superiores


ROOT = Path(__file__).resolve().parents[1]
SALIDAS = ROOT / "salidas"

COLUMNAS = [
    "caso",
    "prueba",
    "valor",
    "referencia",
    "tolerancia",
    "unidad",
    "cumple",
    "observacion"
]


def leer_resultados(ruta):
    """Lee los resultados y excluye casos fallidos."""

    resultados = []

    with open(ruta, encoding="utf-8") as archivo:
        for fila in csv.DictReader(archivo):

            if fila["estado"] != "ok":
                print("Caso excluido:", fila["caso"])
                continue

            columnas_numericas = [
                "q_N_mm",
                "Ec_MPa",
                "u_c_mm",
                "RAy_N",
                "RBy_N",
                "sx_m_MPa",
                "sx_c_MPa"
            ]

            for columna in columnas_numericas:
                fila[columna] = float(fila[columna])

                if not math.isfinite(fila[columna]):
                    raise ValueError(
                        "Resultado no finito: " + fila["caso"]
                    )

            resultados.append(fila)

    return resultados


def registro(caso, prueba, valor, ref,
             tolerancia, unidad, cumple, observacion):

    return {
        "caso": caso,
        "prueba": prueba,
        "valor": valor,
        "referencia": ref,
        "tolerancia": tolerancia,
        "unidad": unidad,
        "cumple": cumple,
        "observacion": observacion
    }


def verificar_equilibrio(resultados, p):
    """Comprueba el equilibrio de cada caso resuelto."""

    filas = []

    for r in resultados:

        comprobacion = equilibrio(
            r["RAy_N"],
            r["RBy_N"],
            r["q_N_mm"],
            p["L_mm"]
        )

        filas.append(registro(
            r["caso"],
            "Equilibrio vertical",
            comprobacion["error_pct"],
            0,
            0.1,
            "%",
            comprobacion["cumple"],
            "Suma de reacciones frente a q*L"
        ))

    return filas


def verificar_convergencia(resultados):
    """Compara los resultados de las mallas M2 y M3."""

    mallas = {r["malla"]: r for r in resultados}

    if "M2" not in mallas or "M3" not in mallas:
        raise ValueError("Faltan resultados validos de M2 o M3")

    m2 = mallas["M2"]
    m3 = mallas["M3"]

    for clave in ["q_N_mm", "Ec_MPa"]:
        if m2[clave] != m3[clave]:
            raise ValueError("M2 y M3 tienen distintas entradas")

    variables = [
        ("u_c_mm", 2, "mm"),
        ("sx_m_MPa", 5, "MPa"),
        ("sx_c_MPa", 5, "MPa")
    ]

    filas = []

    for variable, tolerancia, unidad in variables:

        c = convergencia(
            m2[variable],
            m3[variable],
            tolerancia
        )

        filas.append(registro(
            "M2-M3",
            "Convergencia " + variable,
            c["valor"],
            0,
            c["tolerancia"],
            "%" if c["tipo"] == "porcentual" else unidad,
            c["cumple"],
            "Comparacion respecto de la malla fina M3"
        ))

    return filas


def verificar_carga_nodal(p):
    """Comprueba la distribucion de las fuerzas nodales."""

    filas = []

    with open(ROOT / "datos/mallas.csv") as archivo:

        for r in csv.DictReader(archivo):

            malla = crear_malla(
                int(r["nx"]),
                int(r["nym"]),
                int(r["nyc"]),
                p["L_mm"],
                p["hm_mm"],
                p["hc_mm"]
            )

            q = p["q_N_mm"]

            fuerzas = fuerzas_superiores(malla, q)

            total = sum(fuerza for nodo, fuerza in fuerzas)

            esperado = -q * p["L_mm"]

            filas.append(registro(
                r["malla"],
                "Resultante nodal calculada",
                total,
                esperado,
                1e-6,
                "N",
                abs(total - esperado) <= 1e-6,
                "Comprobacion previa al solver, caso base"
            ))

    return filas


def guardar_verificaciones(filas, ruta):

    ruta.parent.mkdir(parents=True, exist_ok=True)

    with open(ruta, "w", newline="", encoding="utf-8") as archivo:

        escritor = csv.DictWriter(
            archivo,
            fieldnames=COLUMNAS
        )

        escritor.writeheader()
        escritor.writerows(filas)


def verificar_referencia(resultados, p):
    """Compara el solver con la referencia Euler-Bernoulli."""

    filas = []

    for r in resultados:

        ref = referencia(
            p,
            r["q_N_mm"],
            r["Ec_MPa"]
        )

        valores = {
            "u_c_mm": -ref["flecha_mm"],
            "RAy_N": ref["RAy_N"],
            "RBy_N": ref["RBy_N"],
            "sx_m_MPa": ref["sx_m_MPa"],
            "sx_c_MPa": ref["sx_c_MPa"]
        }

        for variable, esperado in valores.items():

            calculado = r[variable]

            diferencia = abs(calculado - esperado)

            if abs(esperado) > 1e-8:

                error = 100 * diferencia / abs(esperado)
                unidad = "%"

            else:

                error = diferencia

                if variable == "u_c_mm":
                    unidad = "mm"
                elif variable in ["RAy_N", "RBy_N"]:
                    unidad = "N"
                else:
                    unidad = "MPa"

            filas.append(registro(
                r["caso"],
                "Comparacion analitica " + variable,
                error,
                0,
                "",
                unidad,
                "No aplica",
                f"Solver={calculado}; "
                f"Euler-Bernoulli={esperado}. "
                "Sin umbral obligatorio."
            ))

    return filas


def verificar_linealidad(resultados):
    """Comprueba el escalamiento con q a Ec fijo."""

    filas = []

    variables = [
        "u_c_mm",
        "RAy_N",
        "RBy_N",
        "sx_m_MPa",
        "sx_c_MPa"
    ]

    grupos = {}

    for r in resultados:

        clave = (r["malla"], r["Ec_MPa"])

        grupos.setdefault(clave, []).append(r)

    for clave, grupo in grupos.items():

        bases = [
            r for r in grupo
            if math.isclose(r["q_N_mm"], 8.0)
        ]

        if len(bases) != 1:

            filas.append(registro(
                str(clave),
                "Linealidad",
                "",
                "",
                "",
                "",
                "No evaluado",
                "Falta un caso base valido y unico"
            ))

            continue

        base = bases[0]

        for r in grupo:

            if r is base:
                continue

            factor = r["q_N_mm"] / base["q_N_mm"]

            for variable in variables:

                esperado = base[variable] * factor

                c = convergencia(
                    r[variable],
                    esperado,
                    0.1
                )

                if c["tipo"] == "porcentual":
                    unidad = "%"
                elif variable == "u_c_mm":
                    unidad = "mm"
                elif variable in ["RAy_N", "RBy_N"]:
                    unidad = "N"
                else:
                    unidad = "MPa"

                filas.append(registro(
                    r["caso"],
                    "Linealidad " + variable,
                    c["valor"],
                    0,
                    c["tolerancia"],
                    unidad,
                    c["cumple"],
                    f"Ec fijo; factor de carga={factor}"
                ))

    return filas


def verificar_apdl_pymapdl(apdl, pymapdl, p):
    """Compara APDL y PyMAPDL para el caso base M1."""

    if pymapdl["malla"] != "M1":
        raise ValueError("La comparacion requiere M1")

    if not math.isclose(
        pymapdl["q_N_mm"], p["q_N_mm"]
    ):
        raise ValueError("La carga no coincide")

    if not math.isclose(
        pymapdl["Ec_MPa"], p["Ec_MPa"]
    ):
        raise ValueError("El modulo Ec no coincide")

    equivalencias = [
        ("UMID", "u_c_mm", "mm"),
        ("RAY", "RAy_N", "N"),
        ("RBY", "RBy_N", "N"),
        ("SXM", "sx_m_MPa", "MPa"),
        ("SXC", "sx_c_MPa", "MPa")
    ]

    filas = []

    for clave_apdl, clave_py, unidad in equivalencias:

        valor_apdl = float(apdl[clave_apdl])
        valor_py = float(pymapdl[clave_py])

        c = convergencia(
            valor_py,
            valor_apdl,
            0.1
        )

        filas.append(registro(
            "M1",
            "APDL vs PyMAPDL " + clave_py,
            c["valor"],
            0,
            c["tolerancia"],
            "%" if c["tipo"] == "porcentual" else unidad,
            c["cumple"],
            f"APDL={valor_apdl}; PyMAPDL={valor_py}"
        ))

    return filas


def escribir_tablas(conv, param, p, verificaciones):
    """Genera las filas de los cuadros numéricos del informe."""
    destino = ROOT / "informe" / "tablas"
    destino.mkdir(exist_ok=True)
    variables = ("u_c_mm", "sx_m_MPa", "sx_c_MPa")
    filas = []
    for caso in sorted(conv, key=lambda fila: fila["malla"]):
        filas.append([caso["malla"], caso["nelem"], caso["nnodos"],
                      *(f"{caso[v]:.4f}" for v in variables)])
    ref = referencia(p, p["q_N_mm"], p["Ec_MPa"])
    filas.append(["Analítica", "--", "--", f"{-ref['flecha_mm']:.4f}",
                  f"{ref['sx_m_MPa']:.4f}", f"{ref['sx_c_MPa']:.4f}"])
    cambios = {fila["prueba"]: fila for fila in verificaciones
               if fila["caso"] == "M2-M3"}
    pruebas = [cambios["Convergencia " + v] for v in variables]
    if any(f["unidad"] != "%" for f in pruebas):
        raise ValueError("El cuadro porcentual requiere referencias no nulas.")
    filas.append([r"Cambio [\%]", "--", "--", *(f"{f['valor']:.4f}" for f in pruebas)])
    filas.append([r"Límite [\%]", "--", "--", *(f["tolerancia"] for f in pruebas)])
    barrido = {(r["q_N_mm"], r["Ec_MPa"]): r["u_c_mm"] for r in param}
    modulos = sorted({ec for _, ec in barrido})
    sensibilidad = [[f"{q:.1f}", *(f"{barrido[q, ec]:.4f}" for ec in modulos)]
                    for q in sorted({q for q, _ in barrido})]
    for nombre, tabla in [("convergencia", filas), ("sensibilidad", sensibilidad)]:
        texto = "\n".join(" & ".join(map(str, fila)) + r" \\" for fila in tabla)
        if nombre == "convergencia":
            formato = "lrrrrr"
            cabecera = r"Malla & Elementos & Nodos & $U_Y$ [mm] & $S_{X,m}$ [MPa] & $S_{X,c}$ [MPa]"
        else:
            formato = "lrrr"
            cabecera = " & ".join([r"$q$ [N/mm]"] + [f"$E_c={ec:g}$ MPa" for ec in modulos])
        texto = (r"\begin{tabular}{" + formato + r"}\toprule" + "\n" +
                 cabecera + r" \\\midrule" + "\n" + texto +
                 "\n" + r"\bottomrule\end{tabular}")
        (destino / (nombre + ".tex")).write_text(texto + "\n", encoding="utf-8")


def main():

    import argparse

    parser = argparse.ArgumentParser(
        description="Verificaciones de la viga bicapa"
    )

    parser.add_argument("--convergencia", type=Path)
    parser.add_argument("--parametrico", type=Path)
    parser.add_argument("--apdl", type=Path)

    args = parser.parse_args()

    p = json.loads(
        (ROOT / "datos/modelo.json").read_text()
    )

    filas = verificar_carga_nodal(p)

    # Modo preliminar: no requiere ANSYS.
    if not any([
        args.convergencia,
        args.parametrico,
        args.apdl
    ]):

        guardar_verificaciones(
            filas,
            SALIDAS / "verificacion_previa.csv"
        )

        for fila in filas:
            print(
                fila["caso"],
                fila["prueba"],
                fila["valor"],
                "N - Cumple:",
                fila["cumple"]
            )

        print("Verificacion previa guardada.")
        return

    # Modo completo: requiere resultados reales.
    if not all([
        args.convergencia,
        args.parametrico,
        args.apdl
    ]):
        parser.error(
            "Debe proporcionar los tres archivos "
            "de resultados."
        )

    conv = leer_resultados(args.convergencia)
    param = leer_resultados(args.parametrico)

    if len(conv) != 3:
        raise ValueError(
            "Se requieren tres casos validos "
            "de convergencia."
        )

    if len(param) != 9:
        raise ValueError(
            "Se requieren nueve casos "
            "parametricos validos."
        )

    if {r["malla"] for r in conv} != {
        "M1", "M2", "M3"
    }:
        raise ValueError("Mallas de convergencia incorrectas")

    esperados = {
        (q, ec)
        for q in [6.4, 8.0, 9.6]
        for ec in [24000.0, 30000.0, 36000.0]
    }

    obtenidos = {
        (r["q_N_mm"], r["Ec_MPa"])
        for r in param
    }

    if obtenidos != esperados:
        raise ValueError("Casos parametricos incorrectos")

    if len({r["malla"] for r in param}) != 1:
        raise ValueError(
            "El estudio parametrico debe usar "
            "una sola malla."
        )

    for r in conv:
        if (
            r["q_N_mm"] != p["q_N_mm"]
            or r["Ec_MPa"] != p["Ec_MPa"]
        ):
            raise ValueError(
                "Entradas incorrectas en convergencia"
            )

    apdl = json.loads(
        args.apdl.read_text(encoding="utf-8")
    )

    m1 = next(
        r for r in conv if r["malla"] == "M1"
    )

    # Equilibrio vertical.
    filas.extend(
        verificar_equilibrio(conv + param, p)
    )

    # Convergencia M2-M3.
    filas.extend(
        verificar_convergencia(conv)
    )

    # Comparacion entre metodos.
    filas.extend(
        verificar_apdl_pymapdl(apdl, m1, p)
    )

    # Comparacion analitica.
    filas.extend(
        verificar_referencia(conv + param, p)
    )

    # Escalamiento lineal.
    filas.extend(
        verificar_linealidad(param)
    )

    escribir_tablas(conv, param, p, filas)
    destino = SALIDAS / "verificacion.csv"

    guardar_verificaciones(filas, destino)

    aprobadas = sum(
        f["cumple"] == True for f in filas
    )

    rechazadas = sum(
        f["cumple"] == False for f in filas
    )

    informativas = len(filas) - aprobadas - rechazadas

    print("POSTPROCESO FINALIZADO")
    print("Verificaciones:", len(filas))
    print("Aprobadas:", aprobadas)
    print("No aprobadas:", rechazadas)
    print("Informativas:", informativas)
    print("Archivo generado:", destino)


if __name__ == "__main__":
    main()