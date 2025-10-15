# ---------------------------------------------
# Clasificación de Objetos Tecnológicos
# Aprendizaje Supervisado - Reglas Simples
# ---------------------------------------------

import pandas as pd

# 1️⃣ Datos de ejemplo
data = {
    "Objeto": ["Smartphone", "Laptop", "Smartwatch", "Impresora", "Tablet", "PC de escritorio"],
    "Portátil": ["Sí", "Sí", "Sí", "No", "Sí", "No"],
    "Conectividad": ["WiFi, 4G", "WiFi", "Bluetooth", "USB", "WiFi", "Ethernet"],
    "Pantalla táctil": ["Sí", "No", "Sí", "No", "Sí", "No"],
    "Categoría real": ["Dispositivo móvil", "Computadora", "Dispositivo móvil", "Periférico", "Dispositivo móvil", "Computadora"]
}

df = pd.DataFrame(data)

# 2️⃣ Función de clasificación basada en reglas
def clasificar_objeto(row):
    if row["Portátil"] == "Sí" and row["Pantalla táctil"] == "Sí":
        return "Dispositivo móvil"
    elif row["Portátil"] == "Sí" and row["Pantalla táctil"] == "No":
        return "Computadora"
    elif row["Portátil"] == "No" and row["Conectividad"] == "USB":
        return "Periférico"
    elif row["Portátil"] == "No":
        return "Computadora"
    else:
        return "Desconocido"

# 3️⃣ Aplicar la función a todos los objetos
df["Predicción"] = df.apply(clasificar_objeto, axis=1)

# 4️⃣ Mostrar resultados
print("📊 Clasificación de Objetos Tecnológicos")
print(df)

# 5️⃣ Evaluación simple de aciertos
aciertos = sum(df["Predicción"] == df["Categoría real"])
total = len(df)
print(f"\n✅ Aciertos: {aciertos} de {total}")
print(f"📈 Precisión: {aciertos/total*100:.2f}%")
