```markdown
# 📈🇲🇽 Pulso Bursátil de la BMV (2015–2025) — Dashboard Interactivo

> **"Transformar datos financieros históricos en decisiones visuales claras es una de las habilidades más valiosas en el análisis de datos moderno."**

Bienvenido al repositorio de **Pulso Bursátil de la BMV (2015–2025)**, una aplicación web interactiva construida con **Python**, **Streamlit** y **Plotly Express** para explorar el comportamiento de emisoras representativas de la **Bolsa Mexicana de Valores (BMV)** a lo largo de una década clave (2015–2025).

Este proyecto está diseñado como una pieza de **portafolio de datos** enfocada en visualización interactiva, limpieza y validación de datos, y diseño de interfaces analíticas limpias. Permite filtrar por **sector**, **régimen macroeconómico** (`Expansion_Pre_Pandemia`, `Choque_Y_Recuperacion`, `Nearshoring_Y_Tasas`), **nivel de desempeño** y **señales booleanas** (`alta_volatilidad`, `paga_dividendo`, `miembro_ipc`), actualizando en tiempo real *KPIs*, una vista previa configurable del DataFrame y tres gráficos interactivos.

---

## ✨ Características principales

* **Filtros dinámicos combinables:** *Dropdowns* (`selectbox`) para sector, régimen macroeconómico y nivel de desempeño, junto con *checkboxes* para señales booleanas.
* **Vista previa interactiva:** Opción para mostrar u ocultar el DataFrame filtrado con un control deslizante para ajustar la cantidad de filas visibles (entre 5 y 10 registros).
* **Tres visualizaciones interactivas con Plotly Express:**
  * **Gráfico de barras horizontales:** Valor negociado acumulado por emisora (`ticker`), segmentado por sector.
  * **Gráfico de dona (*Donut chart*):** Distribución porcentual y de conteo de periodos según el nivel de desempeño (`Alcista`, `Lateral`, `Bajista`).
  * **Histograma:** Distribución de frecuencias del rendimiento porcentual del periodo (`rendimiento_periodo_pct`) agrupado por régimen macroeconómico.

---

## 🛠️ Tecnología utilizada

* **Lenguaje principal:** **Python** para el procesamiento, filtrado y estructuración de datos.
* **Framework web interactivo:** **Streamlit** para la construcción rápida del panel de control, *KPIs*, *widgets* y diseño *wide*.
* **Visualización de datos:** **Plotly Express** para gráficos interactivos responsivos (*hover*, leyenda interactiva y ancho completo de contenedor).
* **Manipulación tabular:** **pandas** para la lectura del CSV, parseo de fechas y normalización de columnas booleanas.
* **Formato de datos:** **CSV** (`data/datos.csv`) con 80 registros y 21 columnas (fechas, categorías, métricas numéricas y booleanos).

---

## 🚀 Instalación y ejecución en local

Sigue estos pasos para ejecutar el dashboard en tu computadora:

1. **Clona el repositorio en tu máquina local:**

   ```bash
   git clone [https://github.com/TU_USUARIO/pulso-bursatil-bmv-2015-2025.git](https://github.com/TU_USUARIO/pulso-bursatil-bmv-2015-2025.git)
   cd pulso-bursatil-bmv-2015-2025

```

2. *(Opcional pero recomendado)* **Crea y activa un entorno virtual:**
```bash
python -m venv .venv
# En Windows (PowerShell):
.venv\Scripts\Activate.ps1
# En macOS / Linux:
source .venv/bin/activate

```


3. **Instala las dependencias desde `requirements.txt`:**
Asegúrate de contar con un archivo `requirements.txt` que incluya al menos `streamlit`, `pandas` y `plotly`:
```text
streamlit
pandas
plotly

```


Luego ejecuta la instalación:
```bash
pip install -r requirements.txt

```


4. **Verifica la estructura del proyecto y ejecuta la aplicación con `streamlit run`:**
```text
pulso-bursatil-bmv-2015-2025/
├── app.py
├── requirements.txt
├── README.md
└── data/
    └── datos.csv

```


Inicia el servidor local de Streamlit:
```bash
streamlit run app.py

```


Una vez que cargue en tu navegador, podrás interactuar con los filtros y explorar los gráficos en tiempo real. ¡Mucho éxito construyendo y compartiendo tu portafolio de datos! 🌟

```

```