import pandas as pd
import plotly.express as px
import streamlit as st

car_data = pd.read_csv("vehicles_us.csv")

st.header('TABLERO INTERACTIVO SOBRE DATOS DE VEHÍCULOS') # Crear el encabezado de la aplicación

st.subheader('Visualizador de datos') # Crear un subencabezado para mostrar los datos
st.dataframe(car_data, use_container_width=True)

st.subheader('Relación entre el año del modelo, la condición del vehículo y el kilometraje') # Crear un subencabezado
hist_button = st.button('Año del modelo VS. la condición del vehículo') # crear un botón para construir el histograma

if hist_button:# Al hacer clic en el botón
         # Escribir un mensaje
        st.write('Creación de un histograma para mostrar la relación entre el año del modelo y la condición del vehículo')
         
         # crear un histograma
        fig = px.histogram(car_data,
                     x="model_year",
                     color="condition",
                     title="Distribución de Condición del Vehículo según Año del Modelo",
                     labels={"model_year": "Año del modelo", "count": "Cantidad de vehículos", "condition": "Condición"},
                     template="plotly_white",
                     barmode="overlay"
                     )
        fig.update_yaxes(title_text="Cantidad de vehículos") # actualizar el título del eje y
         # mostrar un gráfico Plotly interactivo
        st.plotly_chart(fig, use_container_width=True)


hist_button = st.button('Ver la distribución del kilometraje') # crear un botón para construir el histograma

if hist_button:# Al hacer clic en el botón
         # Escribir un mensaje
        st.write('Creación de un histograma para mostrar mostrar la distribución del kilometraje de los vehículos')
         
        # Crear un histograma para mostrar la distribución del kilometraje
        fig = px.histogram(car_data,
                   x="odometer",
                   title="Distribución de Kilometraje",
                   nbins=50,
                   labels={"odometer": "Kilometraje (en Millas)", "count": "Cantidad de vehículos"},
                   template="plotly_white",
                   color_discrete_sequence=["#EBBD25"]
                   )
        fig.update_yaxes(title_text="Cantidad de vehículos") # actualizar el título del eje y
        
        # Mostrar un gráfico Plotly interactivo
        st.plotly_chart(fig, use_container_width=True)



st.subheader('Relación entre el año del modelo y el precio') # Crear un subencabezado para la sección de diagramas de dispersión
build_scatter = st.checkbox('Año del modelo VS. el precio del vehículo') # crear una casilla de verificación para construir el gráfico de dispersión

if build_scatter:# al hacer clic en la casilla de verificación
        # escribir un mensaje
        st.write('Creación de un gráfico de dispersión para mostrar la relación entre el año del modelo y el precio del vehículo')
        
        # Crear un gráfico de dispersión para mostrar la relación entre el año del modelo y el precio
        fig = px.scatter(car_data,
            x="model_year",
            y="price",
            opacity=0.4,
            title="Precio según año del modelo",
            labels={
                "model_year": "Año del modelo",
                "price": "Precio (USD)",
            },
            template="plotly_white",
        )

        # mostrar un gráfico Plotly interactivo
        st.plotly_chart(fig, use_container_width=True)

st.subheader('Análisis de precios') # Crear un subencabezado para la sección de diagramas de lineas y barras
build_lineplot = st.checkbox('Precio promedio por año del modelo')

if build_lineplot: # al hacer clic en la casilla de verificación
        # Escribir un mensaje
        st.write('Creación de un gráfico de líneas para mostrar el precio promedio por año del modelo')

        # Calcular el precio promedio por año
        promedio_precio_x_año = car_data.groupby('model_year')['price'].mean().reset_index()
        
        # Crear un gráfico de líneas para mostrar el precio promedio de vehículos por año
        fig = px.line(promedio_precio_x_año,
            x='model_year',
            y='price',
            title='Precio promedio por año',
            labels={'model_year': 'Año del modelo', 'price': 'Precio promedio (USD)'},
            markers=True,
            template="plotly_white"
        )

        # Mostrar un gráfico Plotly interactivo
        st.plotly_chart(fig, use_container_width=True)


build_lineplot_cylinders = st.checkbox('Precio promedio según número de cilindros')

if build_lineplot_cylinders:
        st.write('Creación de un gráfico de líneas para mostrar el precio promedio por año según número de cilindros')
        
        # Calcular el precio promedio por año y número de cilindros
        año_cilindros_precio = car_data.groupby(['model_year', 'cylinders'])['price'].mean().reset_index()
        
        # Crear un gráfico de líneas para mostrar el precio promedio por año y número de cilindros
        fig = px.line(año_cilindros_precio,
            x="model_year",
            y="price",
            color='cylinders',
            title='Precio promedio por año y número de cilindros',
            labels={'model_year': 'Año del modelo', 'price': 'Precio promedio (USD)', 'cylinders': 'Número de cilindros'},
            template="plotly_white"
            )
        # Mostrar un gráfico Plotly interactivo
        st.plotly_chart(fig, use_container_width=True)

build_barplot = st.checkbox('Precio promedio por tipo de vehículo')

if build_barplot:
        st.write('Creación de un gráfico de barras para mostrar el precio promedio por tipo de vehículo')
        # Calcular el precio promedio por tipo de vehículo
        type_price = car_data.groupby('type')['price'].mean().reset_index()
        
        # Crear un gráfico de barras para mostrar el precio promedio por tipo de vehículo
        fig = px.bar(type_price,
             x='type',
             y='price',
             title='Precio promedio por tipo de vehículo',
             labels={'type': 'Tipo de vehículo', 'price': 'Precio promedio (USD)'},
             template="plotly_white",
             color_discrete_sequence=["#25D4EB"]
        )
        # Mostrar un gráfico Plotly interactivo
        st.plotly_chart(fig, use_container_width=True)