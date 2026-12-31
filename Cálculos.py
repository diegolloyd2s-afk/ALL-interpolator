from Tablas import T_A4, cols_A4
import numpy as np
# interp1d: función de SciPy que construye una función de interpolación a partir de puntos conocidos.
# SciPy (Scientific Python) es una biblioteca para matemáticas, ciencias e ingeniería.
# A diferencia de las funciones de interpolación que vimos en clase, interp1d genera una función reutilizable que podemos llamar para cualquier valor de x.
from scipy.interpolate import interp1d
def interpolar(x_vals, y_vals, x_query, kind='linear', extrapolate=False):
    # Definimos qué hacer si el usuario pide un valor fuera del rango de la tabla.
    # Si extrapolate=True, la función extiende la curva más allá de los datos tabulados.
    # Si extrapolate=False (por defecto, más seguro), devuelve el valor del extremo más cercano.
    fill = 'extrapolate' if extrapolate else (y_vals[0], y_vals[-1])
    # bounds_error=False: en vez de lanzar un error si x_query está fuera del rango,
    # usa el fill_value que definimos arriba (comportamiento controlado en lugar de crash).
    f = interp1d(x_vals, y_vals, kind=kind, fill_value=fill, bounds_error=False)
    # usamos float para evitar manejar arrays como resultado
    resultado = float(f(x_query))
    # Advertencia para el usuario si se pasó de los límites de la tabla
    if not extrapolate and (x_query < x_vals[0] or x_query > x_vals[-1]):
        print(f"ADVERTENCIA: {x_query} está fuera del rango tabulado.")
    return resultado
def A4_sat_T(T_C, propiedad='todas'):
    T_arr = T_A4[:, 0]
    resultado = {}
    # enumerate(cols_A4[1:], start=1): itera sobre las columnas (saltando 'T' que ya es el índice)
    # y nos da (índice_en_array, nombre_columna). start=1 hace que el índice empiece en 1
    # para que coincida con la posición real en la matriz numpy (columna 0 = T, columna 1 = Psat, etc.)
    for i, col in enumerate(cols_A4[1:], start=1):
        val = interpolar(T_arr,T_A4[:, i], T_C, extrapolate=False)
        resultado[col] = val
    if propiedad == 'todas':
        print(f"Tabla A-4 | Agua saturada a T = {T_C} °C")
        for k, v in resultado.items():
            print(f"  {k} = {v:.6g}")
        return resultado
    elif propiedad in resultado:
        print(f"Tabla A-4 | {propiedad}(T={T_C}°C) = {resultado[propiedad]:.6g}")
        return resultado[propiedad]
    else:
        print(f"Propiedad '{propiedad}' no válida. Usa: {cols_A4[1:]}")
        return None