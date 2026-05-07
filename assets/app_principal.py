import streamlit as st
import os

# 1. CONFIGURACIÓN DE PÁGINA
st.set_page_config(
    page_title="Proyecto REX Colombia - Azzorti",
    page_icon="📈",
    layout="wide"
)

# --- INYECCIÓN DE CSS PARA FONDO AMARILLO CORPORATIVO ---
st.markdown("""
    <style>
    .stApp {
        background-color: #FFD700;
    }
    .stMarkdown, .stTitle, .stHeader, .stSubheader, p, li {
        color: #000000 !important;
    }
    /* Contenedor blanco para que los gráficos resalten */
    .stImage {
        background-color: #FFFFFF;
        padding: 15px;
        border-radius: 12px;
        box-shadow: 2px 2px 10px rgba(0,0,0,0.1);
    }
    </style>
    """, unsafe_allow_html=True)

path_logos = "assets/logos/"
path_charts = "assets/charts/"

# --- FUNCIÓN AUXILIAR PARA MOSTRAR GRÁFICOS ---
def mostrar_grafico(nombre_archivo, caption_texto, ancho=None):
    ruta_completa = os.path.join(path_charts, nombre_archivo)
    if os.path.exists(ruta_completa):
        if ancho:
            st.image(ruta_completa, caption=caption_texto, width=ancho)
        else:
            st.image(ruta_completa, caption=caption_texto, use_container_width=True)
    else:
        st.error(f"Archivo no encontrado: {nombre_archivo}")

# 2. HEADER CON LOGOS
col_logo1, col_space, col_logo2 = st.columns([1, 3, 1])
with col_logo1:
    logo_az = os.path.join(path_logos, "logo_azzorti.png")
    if os.path.exists(logo_az):
        st.image(logo_az, width=180)
with col_logo2:
    logo_un = os.path.join(path_logos, "logo_unmsm.jpeg")
    if os.path.exists(logo_un):
        st.image(logo_un, width=150)

# 3. BARRA LATERAL (Con el texto agradable de invitación)
with st.sidebar:
    st.title("📌 Menú de Exposición")
    opcion = st.radio("Selecciona una sección:", [
        "🏠 Presentación",
        "🚀 Proyecto Principal: REX Colombia",
        "📂 Metodología e Indicadores",
        "🔍 Análisis de Comportamiento",
        "📊 Diagnóstico Geográfico",
        "🧠 Análisis de Variables Digitales"
    ])
    st.markdown("---")
    st.markdown("### 🤖 ¿Interesado en la Ciencia de Datos?")
    st.write("¡Hola! Si te da curiosidad ver el código detrás de este análisis o quieres conocer otros proyectos en los que he trabajado, te invito a explorar mi repositorio.")
    st.link_button("🚀 Visitar mi GitHub @MrPinkiePie", "https://github.com/MrPinkiePie?tab=repositories")

# --- SECCIONES ---

if opcion == "🏠 Presentación":
    st.title("Luis Mauricio Aguirre Stornaiuolo")
    st.subheader("Practicante de Ciencia de Datos en Azzorti")
    
    st.markdown("""
    ¡Bienvenidos! Soy estudiante de Economía en la UNMSM y actualmente me desempeño como practicante en el equipo de **Data Science** de Azzorti. 
    
    Azzorti es una empresa líder en venta por catálogo que apuesta por la transformación digital. En mi día a día, me encargo de:
    * **Ejecución y Monitoreo de Modelos:** Asegurar que los procesos de prepedido corran correctamente para cada campaña.
    * **Análisis Exploratorio (EDA):** Investigar por qué ocurren desviaciones en la demanda y cómo podemos ser más precisos.
    * **Detección de Patrones:** Identificar comportamientos atípicos en el uso de nuestra App que puedan estar "ensuciando" nuestras predicciones.
    """)
    st.info("💡 Este dashboard interactivo es un resumen de mi investigación sobre la línea REX en Colombia.")

elif opcion == "🚀 Proyecto Principal: REX Colombia":
    st.title("Mejora del Modelo de Prepedido REX")
    st.markdown("""
    ### El Desafío: Reducir el Sobrante
    En la línea de **Ropa Exterior (REX)** en Colombia, detectamos que el modelo estaba pidiendo más mercadería de la que realmente se vendía. Esto genera un costo por inventario inmovilizado.
    
    ### Mi Misión en este Proyecto:
    Mi objetivo es encontrar **variables de comportamiento digital** (cómo navegan las asesoras en la app) para limpiar la señal de demanda. Queremos diferenciar un pedido real de uno hecho "al azar" solo para cumplir metas mínimas.
    """)
    st.success("🎯 Foco: Refinar el modelo Random Forest integrando el factor humano y digital.")

elif opcion == "📂 Metodología e Indicadores":
    st.header("Metodología y Definiciones de Negocio")
    
    st.subheader("1. Factor Prepedido")
    st.markdown("Para comparar peras con peras, usamos este indicador que nos dice cuántas prendas se piden en promedio por cada asesora activa:")
    st.latex(r'''\text{\Huge Factor Prepedido} = \frac{\sum \text{Unidades Solicitadas}}{\text{Asesoras Únicas (DNI)}}''')
    
    st.markdown("---")
    st.subheader("2. ¿Qué es el Sobrante?")
    st.write("Es el error de exceso. Ocurre cuando el prepedido supera lo que el mercado nacional realmente espera consumir.")
    st.latex(r'''\text{Sobrante} = \max(0, \text{Factor Prepedido} - \text{Factor Nacional})''')
    
    mostrar_grafico("evolutivo_servicio_sobrante.png", "Tendencia Histórica: El reto es cerrar la brecha del sobrante.")

elif opcion == "🔍 Análisis de Comportamiento":
    st.header("Hipótesis del 'Picoteo' Digital")
    st.markdown("""
    Analizamos si el comportamiento de navegación influye en la calidad del pedido. 
    **La hipótesis:** Asesoras que visitan pocas páginas pero piden muchas prendas podrían estar "picoteando" o eligiendo al azar para completar su pedido mínimo.
    """)
    
    mostrar_grafico("scatter_dispersion_paginas_vs_prendas.png", "Relación: Páginas Visitadas vs. Prendas Pedidas")
    
    col1, col2 = st.columns(2)
    with col1:
        mostrar_grafico("boxplot_intensidad_picoteo.png", "Intensidad: ¿Cuánto piden según su nivel de exploración?")
    with col2:
        mostrar_grafico("tasa_ineficiencia_paginas.png", "Tasa de Ineficiencia: A menor exploración, mayor probabilidad de error.")

elif opcion == "📊 Diagnóstico Geográfico":
    st.header("Top 15 Departamentos con Sobrante Crítico")
    st.markdown("""
    No todos los errores son iguales. Aquí nos enfocamos en el **Top 10% de productos con mayor sobrante** (Percentil 0.90) para ver en qué departamentos de Colombia se concentra el problema financiero.
    """)
    mostrar_grafico("analisis_geografico_error.png", "Zonas geográficas donde el modelo sobreestima más la demanda.")

elif opcion == "🧠 Análisis de Variables Digitales":
    st.header("Análisis de Correlación Exploratoria")
    st.markdown("""
    Antes de entrenar un modelo, exploramos cómo se relacionan las variables. Aquí vemos si el número de tallas, páginas o precios tienen una correlación real con el volumen pedido.
    """)
    mostrar_grafico("matriz_correlacion_spearman.png", "Heatmap de Correlación: Entendiendo las señales del negocio.", ancho=800)