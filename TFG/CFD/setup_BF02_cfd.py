# -*- coding: utf-8 -*-
"""
Autodesk CFD 2027 - Configuracion del escenario activo para Biorreactor BF-02
USO:
  1. En Autodesk CFD 2027: New -> Browse -> selecciona BF-02_CFD.sat (unidades: m) -> Create.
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
        DSE.UI.ShowMessage("ERROR: Abre primero BF-02_CFD.sat (New -> Browse) antes de ejecutar este script.")
        return

    log = ["=== Configurando escenario activo para BF-02 ==="]
    safe_set(scenario, "flow", "On", log)
    safe_set(scenario, "heatTransfer", "Off", log)
    safe_set(scenario, "radiation", "Off", log)
    safe_set(scenario, "turbulence", "On", log)
    safe_set(scenario, "turbModel", "SST k-omega", log)
    safe_set(scenario, "advectionScheme", "ADV 5", log)
    safe_set(scenario, "iterations", 400, log)
    safe_set(scenario, "automaticConvergenceAssessment", "On", log)
    safe_set(scenario, "meshEnhancement", "On", log)
    safe_set(scenario, "numberOfLayers", 4, log)
    safe_set(scenario, "layerFactor", 0.6, log)

    try:
        study.save()
        log.append("  [OK] Design Study guardado.")
    except Exception as e:
        log.append("  [INFO] Guarda manualmente con Ctrl+S (" + str(e) + ").")

    log.append(
        "\n=== SIGUIENTES PASOS EN LA INTERFAZ (BF-02) ===\n"
        "1) Cilindro exterior (fluido): crear/asignar Slurry BF-02 (35 C, 6.7% solidos):\n"
        "   - Densidad: 1015 kg/m3\n"
        "   - Viscosidad: Herschel-Bulkley -> tau0 = 3.0 Pa, K = 0.35 Pa*s^n, n = 0.55\n"
        "   - Limites: mu_min = 0.001 Pa*s, mu_max = 25 Pa*s\n"
        "2) Cilindro interior (region rotativa): Tipo = Rotating Region, fluido = Slurry BF-02,\n"
        "   Velocidad = 26 rpm (v_tip = 3.44 m/s <= 3.5 m/s), Eje Z (0, 0, 1), Centro (0, 0, 0).\n"
        "3) Agitador 3 etapas + 4 deflectores (solidos): asignar Steel (o Suppress en Mesh).\n"
        "4) Cara superior (z = 11.12 m): Boundary Condition -> Slip/Symmetry.\n"
        "5) Mesh Sizing -> Autosize -> Solve (400 iteraciones, SST k-omega, ADV 5)."
    )
    DSE.UI.ShowMessage("\n".join(log))


if __name__ == "__main__":
    main()
