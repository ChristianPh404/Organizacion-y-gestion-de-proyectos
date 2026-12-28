# -*- coding: utf-8 -*-
"""
Autodesk CFD 2027 - Configuracion del escenario activo para Reactor R-03
USO:
  1. En Autodesk CFD 2027: New -> Browse -> selecciona R-03_CFD.sat (unidades: m) -> Create.
  2. Dentro de CFD 2027: Setup -> Design Study Tools -> Script Editor -> Open -> este archivo -> Run.
"""

from CFD import Setup, DSE


def safe_set(obj, attr, val, log):
    try:
        setattr(obj, attr, val)
        log.append("  [OK] " + attr + " = " + str(val))
    except Exception as e:
        log.append("  [INFO] " + attr + " no modificado (" + str(e) + ") -> actual: " + str(getattr(obj, attr, "?")))


def main():
    study = Setup.DesignStudy.Create()
    scenario = study.getActiveScenario()
    if scenario is None:
        DSE.UI.ShowMessage("ERROR: Abre primero R-03_CFD.sat (New -> Browse) antes de ejecutar este script.")
        return

    log = ["=== Configurando escenario activo para R-03 ==="]
    safe_set(scenario, "flow", "On", log)
    safe_set(scenario, "heatTransfer", "Off", log)
    safe_set(scenario, "radiation", "Off", log)
    safe_set(scenario, "turbulence", "Off", log)
    safe_set(scenario, "advectionScheme", "ADV 5", log)
    safe_set(scenario, "iterations", 300, log)
    safe_set(scenario, "automaticConvergenceAssessment", "On", log)
    safe_set(scenario, "meshEnhancement", "On", log)
    safe_set(scenario, "numberOfLayers", 3, log)
    safe_set(scenario, "layerFactor", 0.6, log)

    try:
        study.save()
        log.append("  [OK] Design Study guardado.")
    except Exception as e:
        log.append("  [INFO] Guarda manualmente con Ctrl+S (" + str(e) + ").")

    log.append(
        "\n=== SIGUIENTES PASOS EN LA INTERFAZ (R-03) ===\n"
        "1) Cilindro exterior (fluido): crear/asignar Slurry R-03 (50 C, 20% solidos):\n"
        "   - Densidad: 1050 kg/m3\n"
        "   - Viscosidad: Herschel-Bulkley -> tau0 = 15 Pa, K = 2.0 Pa*s^n, n = 0.42\n"
        "   - Limites: mu_min = 0.001 Pa*s, mu_max = 50 Pa*s\n"
        "2) Cilindro interior (region rotativa): Tipo = Rotating Region, fluido = Slurry R-03,\n"
        "   Velocidad = 18 rpm, Eje Z (0, 0, 1), Centro (0, 0, 0).\n"
        "3) Agitador + rasquetas (solido): asignar Steel (o clic derecho -> Suppress en Mesh).\n"
        "4) Cara superior (z = 8.00 m): Boundary Condition -> Slip/Symmetry.\n"
        "5) Mesh Sizing -> Autosize -> Solve (300 iteraciones, esquema ADV 5)."
    )
    DSE.UI.ShowMessage("\n".join(log))


if __name__ == "__main__":
    main()
