import pandas as pd
import webbrowser
from pathlib import Path

# no se por que me sigue sin ir la ruta relativa y solo me va la absoluta
# 1) Ruta del fichero JSON
FICHERO_JSON = r"C:\Users\Usuario\Desktop\Clase\DI\InformeJSON\code.json"

# 2) Leer el JSON y cargarlo en DataFrame
df = pd.read_json(FICHERO_JSON)

print("=== DATAFRAME ORIGINAL ===")
print(df)

# 3 ordenar por año
df = df.sort_values(by="anio")

# 4 filtrar albumes desde 2010
df = df[df["anio"] >= 2010]

# 5 duración media por canción
df["duracion_media_por_cancion"] = df["duracion_min"] / df["canciones"]

# 6 Resumen por consola
print("\n RESUMEN")
print(f"Número de álbumes desde 2010: {len(df)}")
print(f"Duración total (min): {df['duracion_min'].sum()}")
print(f"Duración media por canción (promedio): {df['duracion_media_por_cancion'].mean():.2f} min")

# 7) Mostrar DataFrame final
print("\n=== DATAFRAME FINAL ===")
print(df)

# 8) Generar HTML
html = df.to_html(index=False)

# 9) Guardar el informe HTML
salida = Path("informe_json.html")
salida.write_text(html, encoding="utf-8")
print(f"\n✅ Informe guardado en: {salida.resolve()}")

# 10) Abrir en el navegador
webbrowser.open(salida.resolve().as_uri())
