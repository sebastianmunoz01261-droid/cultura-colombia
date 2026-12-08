import pandas as pd
import streamlit as st
import plotly.express as px

################################
# CARGA DE LOS DATOS

ruta = 'Espacios_de_las_Artes__las_Culturas_y_los_Saberes.csv'
df = pd.read_csv(ruta)

################################
# CALCULOS

df['Registro'] = 1

num_registros = df['Registro'].sum()
num_municipios = df['DIVIPOLA'].nunique()
num_tipos = df['Tipo_de_lugar'].nunique()

# ESPACIOS CULTURALES POR DEPARTAMENTO

espacios = df.groupby('Departamento')['Registro'].sum().reset_index()
espacios = espacios.sort_values('Registro', ascending=True)

################################
# VISUALIZACION

st.set_page_config(page_title='Cultura Colombia', layout='wide')

st.title('Espacios culturales de Colombia')

st.caption('Esta aplicación permite conocer la distribución de los espacios culturales en Colombia.')

st.caption('¿En qué departamentos se registra la mayor cantidad de espacios culturales?')

st.caption('Fuente: [Datos Abiertos Colombia](https://www.datos.gov.co/Cultura/Espacios-de-las-Artes-las-Culturas-y-los-Saberes/te39-v28f)')

col1, col2, col3 = st.columns(3)

with col1:
    st.metric('Total de registros', num_registros)

with col2:
    st.metric('Códigos de municipio', num_municipios)

with col3:
    st.metric('Tipos de espacios', num_tipos)

# GRAFICO

fig_espacios = px.bar(
    espacios,
    x='Registro',
    y='Departamento',
    title='Espacios culturales por departamento',
    labels={'Registro': 'Cantidad de registros', 'Departamento': 'Departamento'},
    color_discrete_sequence=['#2E8B57']
)

st.plotly_chart(fig_espacios, width='stretch')

################################
# CONSULTA DE ESPACIOS CULTURALES

st.subheader('Consultar espacios culturales')

departamentos = df['Departamento'].sort_values().unique().tolist()

departamento = st.selectbox('Seleccione un departamento', ['Todos'] + departamentos)

filtro = df

if departamento != 'Todos':
    filtro = filtro[filtro['Departamento'] == departamento]

tabla = filtro[['Nombre_del_lugar', 'Tipo_de_lugar', 'Departamento', 'Municipio']]

tabla.columns = ['Nombre del lugar', 'Tipo de espacio', 'Departamento', 'Municipio']

st.dataframe(tabla, hide_index=True)