# Guía de Integración: AutoCAD Plant 3D / AutoCAD 3D $\rightarrow$ SCADA Web 3D

Este documento recoge las indicaciones para modelar la planta en **AutoCAD Plant 3D** (o AutoCAD 3D) y conectarla posteriormente con el visor interactivo [index.html](index.html).

---

## 1. Convenciones Recomendadas al Modelar en AutoCAD Plant 3D

Para que al exportar el modelo 3D a la web el usuario pueda hacer clic sobre cualquier equipo y el SCADA muestre automáticamente sus datos y balances, conviene seguir estas tres reglas sencillas:

1. **Unidades y origen:**
   - Trabajar en **metros (`m`)** con el eje **`Z` hacia arriba** (estándar de AutoCAD).
   - Situar el centro o una esquina de la parcela (24.637 m², P.I. San Isidro, Loja) cerca del origen `(0, 0, 0)` para evitar problemas de precisión numérica en WebGL.

2. **Nomenclatura de Capas y Tags de Equipos:**
   - Nombrar las capas o los equipos/bloques en Plant 3D con su **Tag oficial** o **Área**, por ejemplo:
     - `AREA-100`: `SL-01`, `SL-02`, `SL-03`, `CT-01`, `S-01`, `T-01`, `TR-01`
     - `AREA-200`: `R-01`, `E-04`, `F-01`, `A-01`
     - `AREA-300`: `R-02`, `V-101`, `F-02`, `C-01`
     - `AREA-400`: `R-03`, `BF-01`, `BF-02`
     - `AREA-500`: `Z-01`, `E-01`, `E-05`, `TKR-01`, `A-03A`, `A-03B`, `CR-01`
     - `AREA-600`: `DA-01`, `CF-01`, `A-02`, `Q-01`
   - Si en Plant 3D las tuberías están separadas por capas de servicio (*Biomasa*, *Vapor_HP*, *Etanol*, *Organosolv*, *Biogas*, *Agua*), se conservarán sus colores en el visor web.

3. **Nivel de detalle aconsejado:**
   - Priorizar sólidos 3D limpios (recipientes, columnas, intercambiadores, racks de tuberías, plataformas principales y naves).
   - Evitar modelar miles de tornillos o rejillas hiper-densas que disparen el tamaño del archivo por encima de ~20–30 MB en navegador.

---

## 2. Cómo Exportar desde AutoCAD cuando Termines el Modelo

Cuando tengas el archivo `.dwg` terminado:

1. **Opción recomendada (`.fbx`):**
   - En AutoCAD, escribe el comando **`FBXEXPORT`**.
   - Selecciona todo el modelo 3D de la planta (o las capas principales) y guárdalo en esta misma carpeta como `biorrefineria_loja.fbx`.
   - En el cuadro de opciones de FBX, marca **Incluir materiales** y **Objetos 3D**.
2. **Alternativa:** Guardar también una copia limpia del `.dwg` (comando `EXPORTTOAUTOCAD` si viene de Plant 3D, para convertir objetos AEC/Plant en sólidos 3D estándar).

---

## 3. Qué Hacer Después (Integración en el SCADA)

Cuando tengas el `.dwg` / `.fbx` listo, solo tienes que pedir:

> *"Ya tengo el modelo 3D de la planta en `TFG\SCADA_Biorrefineria\biorrefineria_loja.fbx` (o `.dwg`). Conviértelo a `.glb` y sustituye los bloques básicos de `index.html` por `GLTFLoader` conectando los clics por Tag/Área y los balances."*

Con eso:
1. Se convertirá el `.fbx` a `.glb` optimizado para web.
2. Se cargará tu planta real de AutoCAD Plant 3D dentro de `index.html`.
3. Se vincularán los clics sobre cada equipo real con el panel derecho de diagnóstico y con tu Excel de balances.
