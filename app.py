import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Configuración inicial de la página
st.set_page_config(
    page_title="Tablero de Calidad del Aire en Colombia",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------------------------------------------------
# DICCIONARIO COMPLETO DE VARIABLES (SISAIRE)
# ---------------------------------------------------------
INFO_VARIABLES = {
    # --- CONTAMINANTES ATMOSFÉRICOS ---
        "PM2.5": {
            "tipo": "Contaminante Atmosférico",
            "nombre": "Material Particulado Fino (PM2.5)",
            "unidad": "µg/m³",
            "descripcion": "Partículas respirables de diámetro menor a 2.5 micrómetros. Penetran profundamente en los alveolos pulmonares y el torrente sanguíneo.",
            "fuentes": "Combustión en motores diésel/gasolina, emisiones industriales, incendios forestales y quema de biomasa."
        },
        "PM10": {
            "tipo": "Contaminante Atmosférico",
            "nombre": "Material Particulado Grueso (PM10)",
            "unidad": "µg/m³",
            "descripcion": "Partículas de diámetro menor a 10 micrómetros que quedan retenidas en las vías respiratorias superiores.",
            "fuentes": "Polvo resuspendido de vías no pavimentadas, actividades de construcción, demolición y minería."
        },
        "PST": {
            "tipo": "Contaminante Atmosférico",
            "nombre": "Partículas Suspendidas Totales (PST)",
            "unidad": "µg/m³",
            "descripcion": "Conjunto total de partículas sólidas o líquidas dispersas en la atmósfera, sin distinción de tamaño.",
            "fuentes": "Actividades extractivas, erosión del suelo, procesos de molienda e industrias pesadas."
        },
        "NO": {
            "tipo": "Contaminante Atmosférico",
            "nombre": "Óxido de Nitrógeno (NO)",
            "unidad": "µg/m³",
            "descripcion": "Gas incoloro emitido en procesos de combustión a alta temperatura. Se oxida rápidamente a NO2 en la atmósfera.",
            "fuentes": "Escapes de vehículos a motor, calderas industriales y plantas térmicas."
        },
        "NO2": {
            "tipo": "Contaminante Atmosférico",
            "nombre": "Dióxido de Nitrógeno (NO2)",
            "unidad": "µg/m³",
            "descripcion": "Gas reactivo de color pardo e irritante respiratorio. Precursor principal del smog fotoquímico.",
            "fuentes": "Tráfico vehicular (motores diésel), generación termoeléctrica e industrias."
        },
        "SO2": {
            "tipo": "Contaminante Atmosférico",
            "nombre": "Dióxido de Azufre (SO2)",
            "unidad": "µg/m³",
            "descripcion": "Gas incoloro e irritante de fuerte olor. Contribuye fuertemente a la formación de lluvia ácida.",
            "fuentes": "Combustión de combustibles fósiles ricos en azufre (carbón y fuel oil), refinerías y fundiciones."
        },
        "SO2_TR": {
            "tipo": "Contaminante Atmosférico",
            "nombre": "Azufre Total Reducido (SO2_TR)",
            "unidad": "µg/m³",
            "descripcion": "Compuestos gaseosos de azufre caracterizados por generar malos olores penetrantes.",
            "fuentes": "Plantas de pulpa de papel (kraft), refinerías de petróleo y tratamiento de aguas residuales."
        },
        "O3": {
            "tipo": "Contaminante Atmosférico",
            "nombre": "Ozono Troposférico (O3)",
            "unidad": "µg/m³",
            "descripcion": "Contaminante secundario formado por reacciones químicas entre NOx y compuestos orgánicos en presencia de luz solar.",
            "fuentes": "Reacciones fotoquímicas a partir de emisiones vehiculares e industriales bajo radiación solar intensa."
        },
        "CO": {
            "tipo": "Contaminante Atmosférico",
            "nombre": "Monóxido de Carbono (CO)",
            "unidad": "µg/m³",
            "descripcion": "Gas incoloro e inodoro altamente tóxico que reduce el transporte de oxígeno en la sangre.",
            "fuentes": "Combustión incompleta en motores de vehículos, incendios y calderas."
        },
    
        # --- VARIABLES METEOROLÓGICAS ---
        "VViento": {
            "tipo": "Variable Meteorológica",
            "nombre": "Velocidad del Viento",
            "unidad": "m/s",
            "descripcion": "Rapidez del desplazamiento del aire en la estación de monitoreo. Determina la dispersión de contaminantes.",
            "fuentes": "Diferencias de presión atmosférica y gradientes térmicos locales."
        },
        "DViento": {
            "tipo": "Variable Meteorológica",
            "nombre": "Dirección del Viento",
            "unidad": "Grados (°)",
            "descripcion": "Orientación desde la cual sopla el viento. Clave para identificar la trayectoria y transporte de plumas de contaminación.",
            "fuentes": "Patrones de circulación atmosférica y topografía local."
        },
        "TAire": {
            "tipo": "Variable Meteorológica",
            "nombre": "Temperatura del Aire",
            "unidad": "°C",
            "descripcion": "Medida del calor ambiental en el punto de monitoreo.",
            "fuentes": "Radiación solar y balance térmico de la superficie."
        },
        "TAire2": {
            "tipo": "Variable Meteorológica",
            "nombre": "Temperatura del Aire a 2 metros",
            "unidad": "°C",
            "descripcion": "Temperatura ambiental estandarizada medida a 2 metros de altura sobre el suelo.",
            "fuentes": "Balance de radiación superficial."
        },
        "TAire10": {
            "tipo": "Variable Meteorológica",
            "nombre": "Temperatura del Aire a 10 metros",
            "unidad": "°C",
            "descripcion": "Temperatura ambiental medida en torre meteorológica a 10 metros de altura. Sirve para evaluar gradientes térmicos e inversiones.",
            "fuentes": "Balance térmico en capa límite."
        },
        "Pliquida": {
            "tipo": "Variable Meteorológica",
            "nombre": "Precipitación Líquida",
            "unidad": "mm",
            "descripcion": "Cantidad de lluvia caída. Ayuda al proceso de 'lavado atmosférico' (remoción de partículas suspendidas).",
            "fuentes": "Condensación y eventos nubosos."
        },
        "P": {
            "tipo": "Variable Meteorológica",
            "nombre": "Presión Atmosférica",
            "unidad": "hPa / mmHg",
            "descripcion": "Peso ejercido por la masa de aire sobre la superficie.",
            "fuentes": "Altitud sobre el nivel del mar y sistemas de presión meteorológicos."
        },
        "HAire": {
            "tipo": "Variable Meteorológica",
            "nombre": "Humedad Relativa del Aire",
            "unidad": "%",
            "descripcion": "Proporción de vapor de agua presente en el aire respecto a su punto de saturación.",
            "fuentes": "Evaporación de cuerpos de agua, vegetación y masas de aire húmedo."
        },
        "HAire2": {
            "tipo": "Variable Meteorológica",
            "nombre": "Humedad del Aire a 2 metros",
            "unidad": "%",
            "descripcion": "Humedad relativa del aire estandarizada a 2 metros de altura.",
            "fuentes": "Evaporación superficial."
        },
        "HAire10": {
            "tipo": "Variable Meteorológica",
            "nombre": "Humedad del Aire a 10 metros",
            "unidad": "%",
            "descripcion": "Humedad relativa del aire medida a 10 metros de altura.",
            "fuentes": "Intercambio de humedad en capa límite."
        },
        "RGlobal": {
        "tipo": "Variable Meteorológica",
        "nombre": "Radiación Solar Global",
        "unidad": "W/m²",   # <-- En lugar de r"$W/m^2$"
        },
        "RUVb": {
            "tipo": "Variable Meteorológica",
            "nombre": "Radiación Ultravioleta B (UVB)",
            "unidad": r"$W/m^2$",
            "descripcion": "Fracción de radiación ultravioleta B que alcanza la superficie terrestre.",
            "fuentes": "Radiación solar espectral."
        }
}

# ---------------------------------------------------------
# CARGA Y PREPROCESAMIENTO CON CACHÉ
# ---------------------------------------------------------
@st.cache_data
def cargar_datos():
    # Asegura la lectura independientemente de variaciones menores en el nombre del archivo
    import os
    archivo = 'dataset.csv'
    if not os.path.exists(archivo):
        archivos_csv = [f for f in os.listdir('.') if f.endswith('.csv')]
        if archivos_csv:
            archivo = archivos_csv[0]
            
    df = pd.read_csv(archivo)
    
    # Casteo de columnas flotantes
    cols_float = ['Promedio', 'Suma', 'Mediana', 'Percentil 98', 'Máximo', 'Mínimo']
    for col in cols_float:
        if col in df.columns:
            df[col] = (
                df[col]
                .astype(str)
                .str.replace(',', '', regex=False)
                .str.strip()
            )
            df[col] = pd.to_numeric(df[col], errors='coerce')

    # Formateo DIVIPOLA
    def formatear_divipola(val, longitud):
        if pd.isna(val):
            return val
        val_str = str(val).strip()
        if val_str.upper() in ['N/A', 'NAN', 'NONE', '']:
            return 'N/A'
        if val_str.endswith('.0'):
            val_str = val_str[:-2]
        return val_str.zfill(longitud)

    if 'Código del Departamento' in df.columns:
        df['Código del Departamento'] = df['Código del Departamento'].apply(lambda x: formatear_divipola(x, 2))
    if 'Código del Municipio' in df.columns:
        df['Código del Municipio'] = df['Código del Municipio'].apply(lambda x: formatear_divipola(x, 5))

    return df.dropna(subset=['Variable', 'Año', 'Promedio']).copy()

try:
    df = cargar_datos()
except Exception as e:
    st.error(f"Error al cargar el dataset CSV: {e}")
    st.stop()

# ---------------------------------------------------------
# NAVEGACIÓN LATERAL
# ---------------------------------------------------------
st.sidebar.title("Navegación")
opcion = st.sidebar.radio(
    "Selecciona una vista:",
    [
        "📊 Análisis de Contaminantes",
        "🗺️ Análisis Territorial (Top Municipios)"
    ]
)

st.sidebar.divider()
st.sidebar.success("Dataset cargado correctamente")

# ---------------------------------------------------------
# VISTA 1: ANÁLISIS DE CONTAMINANTES
# ---------------------------------------------------------
if opcion == "📊 Análisis de Contaminantes":
    st.title("📊 Análisis de Contaminantes y Variables Ambientales")
    
    st.markdown("""
    > 🍃 **¿Qué estamos respirando en Colombia?**  
    > Explora la evolución histórica de las principales variables atmosféricas y condiciones meteorológicas del país. 
    > Selecciona cualquier contaminante para descubrir sus **tendencias anuales**, entender de **dónde provienen sus emisiones** 
    > y evaluar su comportamiento con datos oficiales del SISAIRE.
    """)
    st.divider()

    vars_dataset = sorted(df['Variable'].astype(str).unique())
    idx_default = vars_dataset.index('PM2.5') if 'PM2.5' in vars_dataset else 0
    
    var_sel = st.selectbox(
        "Selecciona la Variable o Contaminante a analizar:",
        options=vars_dataset,
        index=idx_default
    )

    if var_sel in INFO_VARIABLES:
        info = INFO_VARIABLES[var_sel]
        tipo_var = info.get("tipo", "Contaminante Atmosférico")
        nombre_var = info.get("nombre", var_sel)
        unidad_var = info.get("unidad", "µg/m³")
        desc_var = info.get("descripcion", "Sin descripción disponible.")
        fuente_var = info.get("fuentes", "Origen ambiental o meteorológico.")
    else:
        tipo_var = "Variable Ambiental"
        nombre_var = var_sel
        unidad_var = "Valor registrado"
        desc_var = "Parámetro registrado en la red de monitoreo."
        fuente_var = "Estaciones de monitoreo ambiental."

    col1, col2 = st.columns(2)
    with col1:
        st.info(f"### 📌 {nombre_var}\n\n**Tipo:** {tipo_var}\n\n**Descripción:** {desc_var}")
    with col2:
        st.warning(f"### ⚙️ Unidad y Origen\n\n**Unidad:** {unidad_var}\n\n**Fuentes / Detalles:** {fuente_var}")

    st.subheader(f"Tendencia Temporal del Promedio Anual: **{nombre_var} ({var_sel})**")

    df_filtrado = df[df['Variable'] == var_sel].copy()

    if not df_filtrado.empty and 'Año' in df_filtrado.columns and 'Promedio' in df_filtrado.columns:
        df_filtrado['Año'] = pd.to_numeric(
            df_filtrado['Año'].astype(str).str.replace(',', '', regex=False), 
            errors='coerce'
        )
        df_filtrado = df_filtrado.dropna(subset=['Año', 'Promedio'])
        df_filtrado['Año'] = df_filtrado['Año'].astype(int)

        tendencia_anual = df_filtrado.groupby('Año')['Promedio'].mean().reset_index()

        etiqueta_eje_y = (
            f"Concentración Promedio ({unidad_var})" 
            if tipo_var == "Contaminante Atmosférico" 
            else f"Promedio Anual ({unidad_var})"
        )

        fig, ax = plt.subplots(figsize=(10, 4.5))
        sns.lineplot(
            data=tendencia_anual, 
            x='Año', 
            y='Promedio', 
            marker='o', 
            color='#1f77b4', 
            linewidth=2.5, 
            markersize=8,
            ax=ax
        )

        ax.set_title(f'Tendencia Histórica de {nombre_var} ({var_sel})', fontsize=12, pad=15, fontweight='bold')
        ax.set_xlabel('Año', fontsize=10)
        ax.set_ylabel(etiqueta_eje_y, fontsize=10, fontweight='bold')
        ax.set_xticks(tendencia_anual['Año'].unique())
        ax.grid(True, linestyle='--', alpha=0.6)

        for _, row in tendencia_anual.iterrows():
            ax.annotate(
                f"{row['Promedio']:.2f}", 
                (row['Año'], row['Promedio']),
                textcoords="offset points", 
                xytext=(0, 8), 
                ha='center', 
                fontsize=9,
                fontweight='bold'
            )

        st.pyplot(fig)
        plt.close(fig)

        with st.expander("Ver tabla de promedios anuales"):
            st.dataframe(
                tendencia_anual.rename(columns={'Año': 'Año', 'Promedio': f'Promedio ({unidad_var})'}),
                use_container_width=True
            )
    else:
        st.warning(f"No hay suficientes datos registrados para la variable '{var_sel}'.")

# ---------------------------------------------------------
# VISTA 2: ANÁLISIS TERRITORIAL
# ---------------------------------------------------------
elif opcion == "🗺️ Análisis Territorial (Top Municipios)":
    st.title("🗺️ Calidad del Aire por Municipio y Departamento")
    
    st.markdown("""
    > 📍 **La calidad del aire en tu región al descubierto.**  
    > Sumérgete en una radiografía geográfica para identificar las zonas más afectadas del territorio nacional. 
    > Compara los niveles de contaminación entre departamentos y descubre mediante **rankings interactivos** 
    > qué municipios registran los mayores impactos históricos.
    """)
    st.divider()

    vars_dataset = sorted(df['Variable'].astype(str).unique())
    var_sel = st.selectbox("Selecciona la Variable a comparar regionalmente:", vars_dataset, index=0)
    
    unidad_var = INFO_VARIABLES.get(var_sel, {}).get("unidad", "Unidad N/A")
    df_cont = df[df['Variable'] == var_sel].copy()

    col_g1, col_g2 = st.columns(2)

    with col_g1:
        st.subheader(f"Top 10 Municipios con Mayor {var_sel}")
        
        top_municipios = (
            df_cont.groupby('Nombre del Municipio')['Promedio']
            .mean()
            .nlargest(10)
            .reset_index()
            .sort_values(by='Promedio', ascending=True)
        )

        fig_bar, ax = plt.subplots(figsize=(6, 4.5))
        sns.barplot(
            data=top_municipios, 
            y='Nombre del Municipio', 
            x='Promedio', 
            palette='Reds_r', 
            ax=ax
        )
        ax.set_title(f'Promedio Histórico - {var_sel}', fontsize=11, fontweight='bold')
        ax.set_xlabel(f'Concentración ({unidad_var})', fontsize=9)
        ax.set_ylabel('')
        ax.grid(True, linestyle='--', alpha=0.5)

        for p in ax.patches:
            val = p.get_width()
            ax.annotate(f'{val:.1f}', (val, p.get_y() + p.get_height() / 2.),
                        ha='left', va='center', xytext=(5, 0), textcoords='offset points', fontsize=8, fontweight='bold')

        st.pyplot(fig_bar)
        plt.close(fig_bar)

    with col_g2:
        st.subheader("Distribución por Departamento")
        
        top_deps = df_cont['Nombre del Departamento'].value_counts().nlargest(8).index
        df_deps = df_cont[df_cont['Nombre del Departamento'].isin(top_deps)]

        fig_box, ax = plt.subplots(figsize=(6, 4.5))
        sns.boxplot(
            data=df_deps, 
            y='Nombre del Departamento', 
            x='Promedio', 
            palette='Set3', 
            ax=ax
        )
        ax.set_title(f'Variabilidad de {var_sel} por Departamento', fontsize=11, fontweight='bold')
        ax.set_xlabel(f'Concentración ({unidad_var})', fontsize=9)
        ax.set_ylabel('')
        ax.grid(True, linestyle='--', alpha=0.5)

        st.pyplot(fig_box)
        plt.close(fig_box)