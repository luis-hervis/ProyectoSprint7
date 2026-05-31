import pandas as pd
import plotly.express as px
import streamlit as st

# Encabezado principal
st.header('Análisis de Anuncios de Venta de Coches')

# Cargar los datos limpios (asegúrate de que el archivo esté en la misma carpeta que app.py)
car_data = pd.read_csv('vehicles_us_cleaned.csv')

st.write("Selecciona los gráficos que deseas visualizar:")

# Histograma
build_hist = st.checkbox('Histograma del kilometraje')

if build_hist: # si la casilla está seleccionada
    st.write('Distribución del kilometraje (odómetro)')
    fig_hist = px.histogram(car_data, x="odometer")
    st.plotly_chart(fig_hist, use_container_width=True)


# Gráfico de dispersión
build_scatter = st.checkbox('Dispersión (Precio vs. Kilometraje)')

if build_scatter:
    st.write('Relación entre precio y kilometraje')
    fig_scatter = px.scatter(car_data, x="odometer", y="price")
    st.plotly_chart(fig_scatter, use_container_width=True)


st.subheader('Exploración Avanzada')

# Gráfico de Caja (Box Plot)
build_box = st.checkbox('Comparar precios por condición')

if build_box:
    st.write('Distribución de precios según la condición del vehículo')
    fig_box = px.box(car_data, x="condition", y="price", color="condition")
    st.plotly_chart(fig_box, use_container_width=True)


# Gráfico Circular (Pie Chart)
build_pie = st.checkbox('Mostrar tipos de combustible')

if build_pie:
    st.write('Proporción de vehículos por tipo de combustible')
    # Preparamos los datos para el pie chart
    fuel_counts = car_data['fuel'].value_counts().reset_index()
    fuel_counts.columns = ['fuel', 'count']
    
    fig_pie = px.pie(fuel_counts, values='count', names='fuel')
    st.plotly_chart(fig_pie, use_container_width=True)


# Gráfico de Barras (Bar Chart)
build_bar = st.checkbox('Ver cantidad por tipo de carrocería')

if build_bar:
    st.write('Cantidad de anuncios según el tipo de vehículo')
    # Un histograma categórico funciona como gráfico de barras en Plotly
    fig_bar = px.histogram(car_data, x="type", color="type")
    st.plotly_chart(fig_bar, use_container_width=True)