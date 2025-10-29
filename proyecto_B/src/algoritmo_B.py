# Imprime un mensaje
print("¡Proyecto B funcionando correctamente!")

import pandas as pd

# Datos simulados de estudiantes
estudiantes = {
    "Nombre": ["Ana", "Luis", "María", "Pedro"],
    "Edad": [20, 19, 21, 22]
}

df = pd.DataFrame(estudiantes)
promedio = df["Edad"].mean()

print("Edades de estudiantes:")
print(df)
print(f"\n Promedio de edad: {promedio:.1f} años")
