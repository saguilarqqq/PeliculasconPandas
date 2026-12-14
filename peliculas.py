import pandas as pd
import matplotlib.pyplot as plt

#1. Leer csv

df = pd.read_csv("peliculas.csv")
print(df)
print(df.columns)

#2. Extraer y transformar datos

 #Crear un nuevo dataframe que contenga únicamente las columnas título, género y calificación

info_principal = df[["titulo", "genero", "calificacion"]]

 #Crear una nueva columna llamada clásica: Es clásica si fue estrenada antes del año 1995

df["clasica"] = df["anio"] < 1995

 #Crear una nueva columna llamada Apreciación:
  #Excelente si tiene más de 8.5
  #Buena entre 7.0 y 8.5
  #Regular entre 5.0 y 7.0
  #Mala entre 3.0 y 5.0
  #Pésima entre 0.0 y 3.0

df["apreciacion"] = df["calificacion"].apply(lambda calificacion: "Excelente" if calificacion >= 8.5 else "Buena" if calificacion >= 7.0 else "Regular" if calificacion >= 5.0 else "Mala" if calificacion >= 3.0 else "Pésima" if calificacion >= 0.0 else None)

 #Exportar el resultado a un archivo.csv

info_principal = df[["titulo", "genero", "calificacion"]].copy()
info_principal["clasica"] = df["clasica"]
info_principal["apreciacion"] = df["apreciacion"]
info_principal.to_csv("output/peliculas_procesadas.csv", index=False)

#3. Analizar datos

 #Calcular y exportar una gráfica de barras en formato.png:

  #-Promedio de calificación por género (generosCalificaciones.png)

promedio_notaGenero = df.groupby("genero")["calificacion"].mean()

  #-Cantidad de películas por género (generosCantidad.png)

cantidad_peliculasGenero = df.groupby("genero").size()

# Crear grafico de barras

promedio_notaGenero.plot.bar(
    figsize=(14,6),
    color='salmon',
    title="Promedio de calificación por género de película"
    )
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("output/generosCalificaciones.png", bbox_inches="tight")
plt.close()

cantidad_peliculasGenero.plot.bar(
    figsize=(14,6),
    color='purple',
    title="Cantidad de películas por género"
    )
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("output/generosCantidad.png", bbox_inches="tight")
plt.close()
