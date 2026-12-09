import pandas as pd
import plotly.express as px
import streamlit as st

# ---------------------------------------------------------------------------
# 1. Configuración general de la página
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="Dashboard Bolsa Mexicana de Valores (2015–2025)",
    page_icon="🇲🇽",
    layout="wide",
)


# ---------------------------------------------------------------------------
# 2. Carga de datos desde data/datos.csv
# ---------------------------------------------------------------------------
@st.cache_data
def cargar_datos(ruta: str) -> pd.DataFrame:
    df = pd.read_csv(ruta)
    df["fecha"] = pd.to_datetime(df["fecha"])

    # Asegurar tipos booleanos limpios si vienen como texto o bool
    for col_bool in ["miembro_ipc", "paga_dividendo", "alta_volatilidad"]:
        if col_bool in df.columns and df[col_bool].dtype != bool:
            df[col_bool] = (
                df[col_bool]
                .astype(str)
                .str.strip()
                .str.lower()
                .isin(["true", "1", "yes", "verdadero"])
            )
    return df


try:
    df = cargar_datos("data/datos.csv")
except FileNotFoundError:
    st.error(
        "⚠️ No se encontró el archivo en `data/datos.csv`. "
        "Verifica la carpeta y el nombre del archivo antes de continuar."
    )
    st.stop()


# ---------------------------------------------------------------------------
# 3. Título y subtítulo llamativos con emojis
# ---------------------------------------------------------------------------
st.title("📈🇲🇽 Pulso Bursátil de la BMV (2015–2025)")
st.markdown(
    "### ✨ Explorador interactivo de emisoras, sectores, rendimientos y volatilidad en México 📊💼"
)
st.caption(
    "Filtra por sector, régimen macroeconómico y señales booleanas para analizar "
    "el comportamiento histórico del mercado accionario mexicano."
)
st.divider()


# ---------------------------------------------------------------------------
# 4. Filtros interactivos (Dropdowns y Checkboxes)
# ---------------------------------------------------------------------------
st.subheader("🎛️ Filtros interactivos")

col_f1, col_f2, col_f3 = st.columns(3)

with col_f1:
    sectores_disponibles = ["Todos"] + sorted(df["sector"].dropna().unique().tolist())
    sector_seleccionado = st.selectbox(
        "🏭 Selecciona un sector (Dropdown)",
        options=sectores_disponibles,
        index=0,
    )

with col_f2:
    regimenes_disponibles = ["Todos"] + sorted(
        df["regimen_macro"].dropna().unique().tolist()
    )
    regimen_seleccionado = st.selectbox(
        "🌎 Régimen macroeconómico (Dropdown)",
        options=regimenes_disponibles,
        index=0,
    )

with col_f3:
    desempenos_disponibles = ["Todos"] + sorted(
        df["nivel_desempeno"].dropna().unique().tolist()
    )
    desempeno_seleccionado = st.selectbox(
        "📊 Nivel de desempeño (Dropdown)",
        options=desempenos_disponibles,
        index=0,
    )

col_c1, col_c2, col_c3 = st.columns(3)

with col_c1:
    solo_alta_volatilidad = st.checkbox(
        "⚡ Solo periodos de alta volatilidad", value=False
    )

with col_c2:
    solo_pagan_dividendo = st.checkbox(
        "💰 Solo emisoras que pagan dividendo", value=False
    )

with col_c3:
    solo_ipc = st.checkbox(
        "🏆 Solo integrantes del IPC", value=False
    )

# Aplicar filtros al DataFrame
df_filtrado = df.copy()

if sector_seleccionado != "Todos":
    df_filtrado = df_filtrado[df_filtrado["sector"] == sector_seleccionado]

if regimen_seleccionado != "Todos":
    df_filtrado = df_filtrado[df_filtrado["regimen_macro"] == regimen_seleccionado]

if desempeno_seleccionado != "Todos":
    df_filtrado = df_filtrado[df_filtrado["nivel_desempeno"] == desempeno_seleccionado]

if solo_alta_volatilidad:
    df_filtrado = df_filtrado[df_filtrado["alta_volatilidad"] == True]

if solo_pagan_dividendo:
    df_filtrado = df_filtrado[df_filtrado["paga_dividendo"] == True]

if solo_ipc:
    df_filtrado = df_filtrado[df_filtrado["miembro_ipc"] == True]

# Validar si quedan registros tras filtrar
if df_filtrado.empty:
    st.warning(
        "🔍 No hay registros que coincidan con la combinación actual de filtros. "
        "Prueba activar 'Todos' o desmarcar algún checkbox."
    )
    st.stop()


# ---------------------------------------------------------------------------
# 5. Métricas rápidas (KPIs) y checkbox de vista previa (5 a 10 filas)
# ---------------------------------------------------------------------------
k1, k2, k3, k4 = st.columns(4)
k1.metric("Registros filtrados", f"{len(df_filtrado):,}")
k2.metric("Emisoras únicas", f"{df_filtrado['ticker'].nunique()}")
k3.metric(
    "Precio cierre promedio",
    f"${df_filtrado['precio_cierre_mxn'].mean():,.2f} MXN",
)
k4.metric(
    "Rendimiento promedio",
    f"{df_filtrado['rendimiento_periodo_pct'].mean():+.2f}%",
)

mostrar_vista_previa = st.checkbox(
    "👀 Mostrar vista previa del DataFrame filtrado", value=True
)

if mostrar_vista_previa:
    filas_a_mostrar = st.slider(
        "Número de filas a mostrar en la vista previa",
        min_value=5,
        max_value=min(10, len(df_filtrado)),
        value=min(7, len(df_filtrado)),
    )
    st.dataframe(
        df_filtrado.head(filas_a_mostrar),
        use_container_width=True,
        hide_index=True,
    )

st.divider()


# ---------------------------------------------------------------------------
# 6. Tres gráficos interactivos con Plotly Express
# ---------------------------------------------------------------------------
st.subheader("📉 Visualizaciones interactivas")

# --- Gráfico 1: Gráfico de barras (Valor negociado total por ticker) ---
df_barras = (
    df_filtrado.groupby(["ticker", "sector"], as_index=False)[
        "valor_negociado_mm_mxn"
    ]
    .sum()
    .sort_values("valor_negociado_mm_mxn", ascending=True)
)

fig_barras = px.bar(
    df_barras,
    x="valor_negociado_mm_mxn",
    y="ticker",
    color="sector",
    orientation="h",
    title="💵 Valor Negociado Acumulado por Emisora (Millones MXN)",
    labels={
        "valor_negociado_mm_mxn": "Valor Negociado (Millones MXN)",
        "ticker": "Emisora (Ticker)",
        "sector": "Sector",
    },
    template="plotly_white",
    text_auto=".2s",
)
fig_barras.update_layout(
    margin=dict(t=55, b=30, l=10, r=10),
    legend_title_text="Sector",
)
st.plotly_chart(fig_barras, use_container_width=True)

# --- Gráficos 2 y 3 lado a lado ---
col_g2, col_g3 = st.columns(2)

# --- Gráfico 2: Gráfico circular (Donut chart por nivel de desempeño) ---
with col_g2:
    df_pie = (
        df_filtrado.groupby("nivel_desempeno", as_index=False)
        .size()
        .rename(columns={"size": "conteo_periodos"})
    )

    fig_pie = px.pie(
        df_pie,
        names="nivel_desempeno",
        values="conteo_periodos",
        hole=0.45,
        title="🥧 Distribución de Periodos por Nivel de Desempeño",
        labels={
            "nivel_desempeno": "Nivel de Desempeño",
            "conteo_periodos": "Cantidad de Periodos",
        },
        color="nivel_desempeno",
        color_discrete_map={
            "Alcista": "#16A34A",
            "Lateral": "#EAB308",
            "Bajista": "#DC2626",
        },
        template="plotly_white",
    )
    fig_pie.update_traces(textposition="inside", textinfo="percent+label")
    fig_pie.update_layout(margin=dict(t=55, b=30, l=10, r=10))
    st.plotly_chart(fig_pie, use_container_width=True)

# --- Gráfico 3: Histograma (Distribución del rendimiento del periodo %) ---
with col_g3:
    fig_hist = px.histogram(
        df_filtrado,
        x="rendimiento_periodo_pct",
        nbins=15,
        color="regimen_macro",
        title="📊 Histograma de Rendimiento del Periodo (%)",
        labels={
            "rendimiento_periodo_pct": "Rendimiento del Periodo (%)",
            "regimen_macro": "Régimen Macroeconómico",
        },
        template="plotly_white",
        opacity=0.82,
    )
    fig_hist.update_layout(
        yaxis_title="Frecuencia",
        margin=dict(t=55, b=30, l=10, r=10),
        legend_title_text="Régimen Macro",
    )
    st.plotly_chart(fig_hist, use_container_width=True)