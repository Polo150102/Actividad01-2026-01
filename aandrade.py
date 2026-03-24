import streamlit as st
import pandas as pd
import numpy as np

# Cargar datos
df = pd.read_csv("Docentes2024_0.csv", encoding='utf-8')

st.title('Dashboard de Cantidad de docentes de IE públicas a nivel nacional - Alejandro Andrade Noa')

total_docentes = df["Docentes_total"].sum()
total_hombres = df["Docentes_hombres"].sum()
total_mujeres = df["Docentes_mujeres"].sum()

col1, col2, col3 = st.columns(3)
col1.metric("Total Docentes", f"{total_docentes:,}")
col2.metric("Docentes Hombres", f"{total_hombres:,}")
col3.metric("Docentes Mujeres", f"{total_mujeres:,}")


tab1, tab2 = st.tabs(["Distribución por Región", "Edades de Docentes"])

#Distribución por Región (con selector)

with tab1:
    st.subheader("Distribución por Región")

    regiones = df["region_e"].unique()
    region_seleccionada = st.selectbox("Selecciona una región", sorted(regiones))

    # Filtrar según la región seleccionada
    df_region_filtrada = df[df["region_e"] == region_seleccionada]

    # Gráfico de línea
    df_distritos = df_region_filtrada.groupby("dist")["Docentes_total"].sum().sort_values()
    st.line_chart(df_distritos)


# Edades de Docentes
with tab2:
    st.subheader("Edades de Docentes")

    # Columnas de edades
    edades_cols = [
        "Docentes_25_menos_años",
        "Docentes_2635_años",
        "Docentes_3645_años",
        "Docentes_4655_años",
        "Docentes_5665_años",
        "Docentes_66_a_mas_años"
    ]

    etiquetas_edades = [
        "Menos de 25 años",
        "26-35 años",
        "36-45 años",
        "46-55 años",
        "56-65 años",
        "Más de 66 años"
    ]

    # Sumar edades para todos los docentes
    df_edades = df[edades_cols].sum()

    df_edad_actualizado = pd.DataFrame({
        "Rango de Edad": etiquetas_edades,
        "Cantidad": df_edades.values
    }).set_index("Rango de Edad")

    st.bar_chart(df_edad_actualizado)

# Tabla completa
with st.expander("Mostrar datos completos"):
    st.dataframe(df)