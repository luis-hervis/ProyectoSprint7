Anuncios de Venta de Vehículos (Sprint 7)

Este proyecto consiste en el desarrollo de una aplicación web interactiva (dashboard) diseñada para explorar y analizar un conjunto de datos sobre anuncios de venta de coches en EE. UU. (`vehicles_us.csv`). La aplicación permite a los usuarios visualizar de forma dinámica las relaciones entre variables clave como el precio, el kilometraje (odómetro), la condición del vehículo, el tipo de combustible y la carrocería mediante gráficos interactivos controlados por casillas de verificación (`st.checkbox`).

## Estructura del Proyecto

El repositorio sigue la jerarquía estándar requerida para asegurar una correcta organización del código y el entorno de desarrollo:

.
├── README.md                  # Descripción del proyecto e instrucciones de ejecución
├── app.py                     # Código principal de la aplicación web de Streamlit
├── vehicles_us.csv            # Conjunto de datos original de anuncios de coches
├── vehicles_us_cleaned.csv    # Conjunto de datos procesado y limpio
├── requirements.txt           # Lista de dependencias del proyecto y sus versiones
└── notebooks/
    └── EDA.ipynb              # Notebook de Jupyter con el Análisis Exploratorio y Limpieza de Datos