# Tablero de Calidad del Aire en Colombia (2011 - 2025)


##  Descripción del Proyecto

Este proyecto consiste en el desarrollo de un tablero web interactivo diseñado para explorar y analizar dinámicamente la calidad del aire y los parámetros meteorológicos monitoreados en Colombia. Desarrollada con **Streamlit** y **Python**, la aplicación permite transformar un análisis de datos estático en una herramienta intuitiva que facilita la toma de decisiones y el entendimiento público sobre la contaminación atmosférica.

El análisis utiliza el dataset oficial ***Calidad_del_Aire_en_Colombia_(Promedio_Anual)*** obtenido del portal de Datos Abiertos del Gobierno Colombiano (SISAIRE). Se eligió este conjunto de datos debido a su alta cobertura temporal y territorial, lo que permite evaluar el comportamiento de los principales contaminantes normados (como PM2.5, PM10, NO2, SO2 y CO) y relacionarlos con dinámicas meteorológicas regionales.

A través de dos vistas interactivas principales (**Análisis de Contaminantes** y **Análisis Territorial**), los usuarios pueden consultar las fuentes de emisión de cada parámetro, evaluar tendencias históricas anuales con autoetiquetado dinámico de unidades y comparar los niveles de contaminación entre departamentos y municipios.

---

## Captura de Pantalla del Dashboard

![Imagen_1](https://github.com/Oscar-Muriel/tablero-calidad-aire/blob/main/Captura%20de%20pantalla%202026-12-08%20131035.png)
![Imagen_2](https://github.com/Oscar-Muriel/tablero-calidad-aire/blob/main/Captura%20de%20pantalla%202026-12-08%20130850.png)
---

## Enlace al Dashboard Publicado

Accede a la aplicación en vivo desplegada en Streamlit Community Cloud:  
**[Ver Tablero Interactivo de Calidad del Aire](https://tablero-calidad-aire-ds5dzzdawggfdaxstusttd.streamlit.app/)**

---

## Hallazgos Principales del EDA

* **Dominancia de Material Particulado (PM2.5 y PM10):** Las concentraciones más críticas corresponden a partículas finas en grandes centros urbanos e industriales, sobrepasando con frecuencia los umbrales de referencia ambiental.
* **Variabilidad Temporal:** Se observan tendencias decrecientes o estabilizaciones en ciertos periodos anuales para contaminantes primarios como el Monóxido de Carbono (CO), asociadas a mejoras tecnológicas en el parque automotor.
* **Concentración Geográfica:** El análisis territorial revela una alta disparidad regional; los municipios pertenecientes a departamentos con alta actividad industrial y alta densidad vehicular registran los promedios anuales más elevados.
* **Comportamiento Secundario del Ozono ($O_3$):** Presenta dinámicas inversas en zonas con alta radiación solar global, actuando como un contaminante secundario clave en temporadas secas.

---

## Instrucciones de Instalación y Ejecución Local

Sigue estos pasos para ejecutar el proyecto en tu entorno local:

### 1. Clonar el repositorio

git clone [https://github.com/TU-USUARIO/TU-REPOSITORIO.git](https://github.com/Oscar-Muriel/tablero-calidad-aire.git)

### 2. Crear y activar un entorno virtual 

python -m venv venv
.\venv\Scripts\activate

### 3. Instalar las dependencias

pip install -r requirements.txt

### 4. Ejecutar la aplicación de Streamlit

streamlit run app.py

Estudiante: Óscar J Muriel

Curso: Programación para el Análisis de Datos

Institución: Universidad Nacional Abierta y a Distancia (UNAD)

Especialización: Analítica de Datos y Ciencia de Datos

Fecha: Diciembre de 2026